"""ClaimCheck: evidence-constrained invoice triage using the real OpenAI SDK locally."""
from __future__ import annotations
import asyncio, json
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, ValidationError
from openai import OpenAI, AsyncOpenAI
import httpx2 as httpx

INVOICES={
    "INV-100":{"billed_cents":12000,"approved_cents":12000,"receipt_present":True},
    "INV-101":{"billed_cents":14000,"approved_cents":10000,"receipt_present":True},
    "INV-102":{"billed_cents":5000,"approved_cents":5000,"receipt_present":False},
}
class ToolArgs(BaseModel):
    model_config=ConfigDict(strict=True,extra="forbid")
    invoice_id:str=Field(pattern=r"^INV-[0-9]{3}$")
class Decision(BaseModel):
    model_config=ConfigDict(strict=True,extra="forbid")
    invoice_id:str
    verdict:Literal["matched","review"]
    delta_cents:int
    reason:Literal["matched","overcharge","receipt_missing","undercharge"]

TOOL={"type":"function","function":{"name":"lookup_invoice","description":"Read approved fictional invoice evidence",
      "parameters":ToolArgs.model_json_schema(),"strict":True}}

class EvidenceError(ValueError):pass

def evidence_for(key: str, tool_message):
    if not tool_message.tool_calls or len(tool_message.tool_calls)!=1:
        raise EvidenceError("exactly_one_tool_call_required")
    call=tool_message.tool_calls[0]
    if call.function.name!="lookup_invoice":
        raise EvidenceError("tool_not_allowed")
    try:args=ToolArgs.model_validate_json(call.function.arguments)
    except ValidationError:raise EvidenceError("invalid_tool_arguments") from None
    if args.invoice_id!=key or args.invoice_id not in INVOICES:
        raise EvidenceError("invoice_not_authorized")
    record=INVOICES[key]
    return call.id,{"invoice_id":key,**record}

def expected(evidence:dict)->Decision:
    delta=evidence["billed_cents"]-evidence["approved_cents"]
    reason=("receipt_missing" if not evidence["receipt_present"] else
            "overcharge" if delta>0 else "undercharge" if delta<0 else "matched")
    return Decision(invoice_id=evidence["invoice_id"],verdict="matched" if reason=="matched" else "review",
                    delta_cents=delta,reason=reason)

def verify_answer(evidence, final)->Decision:
    if final.refusal or not final.parsed:
        raise EvidenceError("structured_decision_unavailable")
    if final.parsed!=expected(evidence):
        raise EvidenceError("decision_not_supported_by_evidence")
    return final.parsed

def start_messages(invoice:str):
    if invoice not in INVOICES:raise EvidenceError("unknown_fixture_invoice")
    return [{"role":"system","content":"Review fictional invoice evidence. Only use lookup_invoice."},
            {"role":"user","content":invoice}]

def continue_messages(messages,assistant,call_id,evidence):
    return messages+[{"role":"assistant","content":assistant.content,"tool_calls":[x.model_dump(exclude_none=True) for x in assistant.tool_calls]},
                     {"role":"tool","tool_call_id":call_id,"content":json.dumps(evidence,sort_keys=True)}]

def triage(client:OpenAI,invoice:str)->Decision:
    messages=start_messages(invoice)
    first=client.chat.completions.create(model="fixture-model",messages=messages,tools=[TOOL],tool_choice="required")
    assistant=first.choices[0].message
    call_id,evidence=evidence_for(invoice,assistant)
    final=client.chat.completions.parse(model="fixture-model",messages=continue_messages(messages,assistant,call_id,evidence),response_format=Decision)
    return verify_answer(evidence,final.choices[0].message)

async def triage_async(client:AsyncOpenAI,invoice:str)->Decision:
    messages=start_messages(invoice)
    first=await client.chat.completions.create(model="fixture-model",messages=messages,tools=[TOOL],tool_choice="required")
    assistant=first.choices[0].message
    call_id,evidence=evidence_for(invoice,assistant)
    final=await client.chat.completions.parse(model="fixture-model",messages=continue_messages(messages,assistant,call_id,evidence),response_format=Decision)
    return verify_answer(evidence,final.choices[0].message)

class FixtureTransport:
    """Scripted server, not an LLM. Only the reserved offline host/path is allowed."""
    def __init__(self,mode="normal"):
        self.mode=mode
        self.calls=[]
    def __call__(self,req):
        assert req.url.host=="offline.invalid" and req.url.path=="/v1/chat/completions"
        assert req.method=="POST"
        payload=json.loads(req.read())
        self.calls.append(payload)
        if self.mode=="limit":
            return httpx.Response(429,json={"error":{"message":"fixture quota","type":"rate_limit","code":"rate_limit"}})
        if payload.get("stream"):
            def chunk(text,finish=None):
                return {"id":"fixture_chunk","object":"chat.completion.chunk","created":0,"model":"fixture-model",
                        "choices":[{"index":0,"delta":{"content":text} if text else {},"finish_reason":finish}]}
            events=[chunk("Evidence "),chunk("checked."),chunk("", "stop")]
            return httpx.Response(200,text="".join("data: "+json.dumps(x)+"\n\n" for x in events)+"data: [DONE]\n\n",
                                  headers={"content-type":"text/event-stream"})
        msgs=payload["messages"]
        invoice=msgs[1]["content"]
        result={"id":"fixture","object":"chat.completion","created":0,"model":"fixture-model",
                "usage":{"prompt_tokens":8,"completion_tokens":3,"total_tokens":11}}
        if msgs[-1]["role"]!="tool":
            name="delete_invoice" if self.mode=="unknown_tool" else "lookup_invoice"
            args=("{broken" if self.mode=="bad_args" else
                  json.dumps({"invoice_id":"INV-102" if self.mode=="wrong_id" else invoice}))
            message={"role":"assistant","content":None,"tool_calls":[{"id":"call_lookup","type":"function",
                     "function":{"name":name,"arguments":args}}]}
            finish="tool_calls"
        else:
            record=json.loads(msgs[-1]["content"])
            assert record=={"invoice_id":invoice,**INVOICES[invoice]}
            decision=expected(record).model_dump()
            if self.mode=="inconsistent":decision["delta_cents"]+=1
            message={"role":"assistant","content":json.dumps(decision)}
            if self.mode=="refusal":message={"role":"assistant","content":None,"refusal":"fixture refusal"}
            finish="stop"
        result["choices"]=[{"index":0,"message":message,"finish_reason":finish}]
        return httpx.Response(200,json=result)
    def client(self):
        return OpenAI(api_key="fixture-only",base_url="https://offline.invalid/v1",max_retries=0,
                      http_client=httpx.Client(transport=httpx.MockTransport(self),trust_env=False))
    def async_client(self):
        return AsyncOpenAI(api_key="fixture-only",base_url="https://offline.invalid/v1",max_retries=0,
                           http_client=httpx.AsyncClient(transport=httpx.MockTransport(self),trust_env=False))

def stream_status(client):
    stream=client.chat.completions.create(model="fixture-model",messages=[{"role":"user","content":"status"}],stream=True)
    with stream:
        return "".join(chunk.choices[0].delta.content or "" for chunk in stream if chunk.choices)

def demo():
    transport=FixtureTransport()
    with transport.client() as client:
        reports=[triage(client,key).model_dump() for key in INVOICES]
        status=stream_status(client)
    return {"decisions":reports,"fixture_http_calls":len(transport.calls),"stream_status":status,
            "mode":"deterministic HTTP fixture; no model inference"}
if __name__=="__main__":print(json.dumps(demo(),indent=2))
