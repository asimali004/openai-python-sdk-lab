import asyncio, socket, unittest
from unittest.mock import patch
from openai import RateLimitError
from project import FixtureTransport,triage,triage_async,stream_status,demo,EvidenceError

class ClaimTests(unittest.TestCase):
    def setUp(self):
        self.block=patch.object(socket.socket,"connect",side_effect=AssertionError("network forbidden"));self.block.start()
    def tearDown(self):self.block.stop()
    def test_matched(self):
        wire=FixtureTransport()
        with wire.client() as client:x=triage(client,"INV-100")
        self.assertEqual((x.verdict,x.delta_cents,x.reason),("matched",0,"matched"))
        self.assertEqual(len(wire.calls),2)
        self.assertEqual(wire.calls[1]["response_format"]["type"],"json_schema")
        self.assertEqual(wire.calls[1]["messages"][-1]["tool_call_id"],"call_lookup")
    def test_overcharge(self):
        with FixtureTransport().client() as client:x=triage(client,"INV-101")
        self.assertEqual((x.verdict,x.reason,x.delta_cents),("review","overcharge",4000))
    def test_missing_receipt(self):
        with FixtureTransport().client() as client:x=triage(client,"INV-102")
        self.assertEqual((x.verdict,x.reason),("review","receipt_missing"))
    def test_async(self):
        async def run():
            async with FixtureTransport().async_client() as client:
                return await triage_async(client,"INV-101")
        self.assertEqual(asyncio.run(run()).delta_cents,4000)
    def test_stream(self):
        with FixtureTransport().client() as client:self.assertEqual(stream_status(client),"Evidence checked.")
    def test_reject_unknown_tool(self):
        wire=FixtureTransport("unknown_tool")
        with wire.client() as client,self.assertRaisesRegex(EvidenceError,"tool_not_allowed"):
            triage(client,"INV-100")
        self.assertEqual(len(wire.calls),1)
    def test_reject_bad_args(self):
        with FixtureTransport("bad_args").client() as client,self.assertRaisesRegex(EvidenceError,"invalid_tool_arguments"):
            triage(client,"INV-100")
    def test_reject_different_invoice(self):
        with FixtureTransport("wrong_id").client() as client,self.assertRaisesRegex(EvidenceError,"invoice_not_authorized"):
            triage(client,"INV-100")
    def test_disagreement(self):
        with FixtureTransport("inconsistent").client() as client,self.assertRaisesRegex(EvidenceError,"decision_not_supported"):
            triage(client,"INV-100")
    def test_refusal(self):
        with FixtureTransport("refusal").client() as client,self.assertRaisesRegex(EvidenceError,"structured_decision_unavailable"):
            triage(client,"INV-100")
    def test_unknown_invoice_never_calls(self):
        wire=FixtureTransport()
        with wire.client() as client,self.assertRaisesRegex(EvidenceError,"unknown_fixture_invoice"):
            triage(client,"INV-000")
        self.assertFalse(wire.calls)
    def test_http_error(self):
        wire=FixtureTransport("limit")
        with wire.client() as client,self.assertRaises(RateLimitError):
            triage(client,"INV-100")
        self.assertEqual(len(wire.calls),1)
    def test_demo_exact_calls(self):
        x=demo();self.assertEqual(x["fixture_http_calls"],7)
        self.assertEqual(len(x["decisions"]),3)
if __name__=="__main__":unittest.main()
