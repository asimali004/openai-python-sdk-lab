# OpenAI Python SDK | Practical Complete Guide

**Version-pinned workshop:** `openai==3.76.1` · **Practical project:** ClaimCheck · Evidence-Constrained Invoice Triage

[Open notebook](openai-python-sdk-practical-complete-guide.ipynb) · [Kaggle notebook](https://www.kaggle.com/code/syedasimalishah/openai-python-sdk-practical-complete-guide) · [Offline HTML](api-tree.html) · [13-library hub](https://github.com/asimali004/ai-engineering-api-notebooks)

[![OpenAI Python SDK API tree — click to explore](api-tree-preview.svg)](https://asimali004.github.io/ai-engineering-api-notebooks/openai.html)

**[Launch the interactive API map](https://asimali004.github.io/ai-engineering-api-notebooks/openai.html)** — expand branches, search sections and inspect the learning tree.

## What is inside?

| Artifact | Purpose |
| --- | --- |
| [openai-python-sdk-practical-complete-guide.ipynb](openai-python-sdk-practical-complete-guide.ipynb) | Exact released workshop; examples, fixtures, references and limitations. |
| [api-tree.html](api-tree.html) | Standalone expandable interactive study map, usable offline in a browser. |
| [project.py](project.py) | New original practical application. |
| [test_project.py](test_project.py) | Local deterministic validation suite. |
| [requirements.txt](requirements.txt) | Project dependencies at tested versions. |

Real SDK against deterministic HTTP fixtures; no live provider calls or charges. 481 of 489 resource/client methods tested per sync and async mode, using strict HTTP fixtures; eight WebSocket methods gated per mode. The tree below reflects the workshop's actual instructional structure and selected API symbols from source code. It is not an exhaustive API-coverage guarantee. Fixture and gated entries are explicitly labeled. See the notebook for the complete version-specific ledger and exact limitations.

## Practical project: ClaimCheck · Evidence-Constrained Invoice Triage

Use Python 3.12 (tested here), a fresh virtual environment, and free package installation. The demonstration and tests need no internet after setup. They use original synthetic data, no keys, no hosted inference and no telemetry.

```bash
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
python -m pip install -r requirements.txt
python project.py
python -m unittest -v test_project.py
```

### Problem
A model can ask for a tool or present a structured recommendation that looks valid while exceeding its authority or contradicting evidence. ClaimCheck uses the actual pinned OpenAI Python SDK against an explicitly injected HTTPX2 in-memory transport.

- **Tool loop:** one allowlisted read-only invoice lookup, strict Pydantic argument validation, invoice ID must match the user-selected fictional invoice, then the actual tool-call ID and evidence are passed back in the chat history.
- **Structured output:** use the SDK's chat completions parse API to obtain a typed Decision and verify every decision against independent deterministic evidence rules. Refusals, malformed tool arguments, unknown tools, cross-invoice access and unsupported recommendations fail closed.
- **Async and streaming:** demonstrate the real AsyncOpenAI client and SSE chunk assembly. A fixture returns HTTP 429 to exercise SDK RateLimitError without retrying.
- **Scope:** fixture transport accepts only the reserved offline.invalid address and exact chat endpoint; dummy key, no actual model inference, no payment or invoice changes. Mock server deliberately returns scripted output rather than measuring AI accuracy. For production, bind identity/authorization to your trusted backend, redact evidence, manage provider cost and timeouts and evaluate live outputs separately.

### Run
`python project.py` executes three fictional invoice triage flows and one stream. The script calls no real service, and does not use an account or stored API key.

```text
INV-100 matched, delta 0
INV-101 review, overcharge 4000 cents
INV-102 review, receipt missing
fixture_http_calls = 7
stream_status = Evidence checked.
```

13 tests verify real request serialization, strict typed parsing, tool-call history, evidence comparison, async invocation, streamed text, unrecognized and cross-invoice tools, refusal, inconsistent structured decision, rate-limit fixture and zero requests on unknown input. Socket connection attempts are forbidden during tests.


**Verified output:** 3 fictional invoices: one match, two review cases (overcharge of 4000 cents and missing receipt); 7 SDK HTTP fixture requests; streaming assembled Evidence checked. All 13 project tests passed in the pinned CPU environment.

## Expand the API study tree

Click each triangle to reveal the real notebook sections, symbols and evidence mode. There are 229 tree nodes including branches; this is a navigation count, not a coverage benchmark. Use the [interactive version](https://asimali004.github.io/ai-engineering-api-notebooks/openai.html) to search and navigate the map. Source-cell indexes refer to the released notebook, not the separate project.

<details open>
<summary><strong>OpenAI Python SDK</strong></summary>


<details>
<summary><strong>Client foundations and text generation</strong></summary>


<details>
<summary><strong>Setup and scope</strong> — Fixture · Section Cell 3 · cell 3</summary>

<p>Notebook section covering Setup and scope. Uses fixtures rather than live services.</p>

</details>

<details>
<summary><strong>Construct an isolated test client</strong> — Fixture · Section 1 · cell 4</summary>

<p>HTTP requests are passed to an in-memory handler. Any unrecognized path fails immediately. The handler logs paths and request data, not secrets.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 1</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>OpenAI</strong> — Fixture · Section 1</summary>

<p>openai.OpenAI appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI</code></p>

</details>

<details>
<summary><strong>base_url</strong> — Fixture · Section 1</summary>

<p>openai.OpenAI.base_url appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.base_url</code></p>

</details>

<details>
<summary><strong>max_retries</strong> — Fixture · Section 1</summary>

<p>openai.OpenAI.max_retries appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.max_retries</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Responses: request, output, usage</strong> — Fixture · Section 2 · cell 6</summary>

<p>Responses uses typed output items, not just a string. Preserve IDs when following up; distinguish token counters from invoices.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 2</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section 2</summary>

<p>openai.OpenAI.responses.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.create</code></p>

</details>

<details>
<summary><strong>retrieve</strong> — Fixture · Section 2</summary>

<p>openai.OpenAI.responses.retrieve appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.retrieve</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Chat Completions: roles and choices</strong> — Fixture · Section 3 · cell 8</summary>

<p>The chat API accepts ordered messages. Iterate choices; do not assume every reply has text, especially tools.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 3</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section 3</summary>

<p>openai.OpenAI.chat.completions.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.chat.completions.create</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Structured output and schema validation</strong> — Fixture · Section 4 · cell 10</summary>

<p>A JSON-shaped string is not trustworthy until validated. Use SDK parsing where supported; application validators are still essential.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 4</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>parse</strong> — Fixture · Section 4</summary>

<p>openai.OpenAI.chat.completions.parse appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.chat.completions.parse</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Function calls and application-controlled execution</strong> — Fixture · Section 5 · cell 12</summary>

<p>Tools are proposals. Never eval arguments or execute arbitrary names. Validate schema, whitelist allowed functions, send the return value with the tool ID, and cap rounds.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 5</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section 5</summary>

<p>openai.OpenAI.chat.completions.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.chat.completions.create</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Streaming: two APIs</strong> — Fixture · Section 6 · cell 14</summary>

<p>SSE events arrive incrementally. Accumulate deltas safely; empty choices and final events are normal. Use a context manager for deterministic cleanup.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 6</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section 6</summary>

<p>openai.OpenAI.chat.completions.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.chat.completions.create</code></p>

</details>

<details>
<summary><strong>openai.OpenAI.responses.create</strong> — Fixture · Section 6</summary>

<p>openai.OpenAI.responses.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.create</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Streaming, embeddings and media</strong></summary>


<details>
<summary><strong>Raw headers and streamed body</strong> — Fixture · Section 7 · cell 16</summary>

<p>Raw response wrappers expose protocol metadata. Streaming raw HTTP body is distinct from model-token streaming.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 7</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section 7</summary>

<p>openai.OpenAI.responses.with_raw_response.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.with_raw_response.create</code></p>

</details>

<details>
<summary><strong>openai.OpenAI.responses.with_streaming_response.create</strong> — Fixture · Section 7</summary>

<p>openai.OpenAI.responses.with_streaming_response.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.with_streaming_response.create</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Embeddings and local ranker</strong> — Fixture · Section 8 · cell 18</summary>

<p>Vectors encode similarity, not confidence. Here vectors are invented. Use normalized cosine scoring and validate dimensions before ranking.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 8</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section 8</summary>

<p>openai.OpenAI.embeddings.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.embeddings.create</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Images and vision request shape</strong> — Fixture · Section 9 · cell 20</summary>

<p>Base64 media may be used instead of public URLs. A tiny locally defined PNG is included as request data. This fixture does not perform vision or image generation.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 9</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section 9</summary>

<p>openai.OpenAI.responses.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.create</code></p>

</details>

<details>
<summary><strong>generate</strong> — Fixture · Section 9</summary>

<p>openai.OpenAI.images.generate appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.images.generate</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Audio request and binary response</strong> — Fixture · Section 10 · cell 22</summary>

<p>Upload a file-like object for transcription or translation. Speech is a binary payload; do not mistake mock bytes for an audio file.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 10</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section 10</summary>

<p>openai.OpenAI.audio.transcriptions.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.audio.transcriptions.create</code></p>

</details>

<details>
<summary><strong>openai.OpenAI.audio.translations.create</strong> — Fixture · Section 10</summary>

<p>openai.OpenAI.audio.translations.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.audio.translations.create</code></p>

</details>

<details>
<summary><strong>openai.OpenAI.audio.speech.create</strong> — Fixture · Section 10</summary>

<p>openai.OpenAI.audio.speech.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.audio.speech.create</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Files, errors, async and lifecycle</strong></summary>


<details>
<summary><strong>Models, files and moderation</strong> — Fixture · Section 11 · cell 24</summary>

<p>File lifecycle requires explicit deletion and purpose awareness. Moderation scores from fixtures cannot establish real-world safety.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 11</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>list</strong> — Fixture · Section 11</summary>

<p>openai.OpenAI.models.list appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.models.list</code></p>

</details>

<details>
<summary><strong>create</strong> — Fixture · Section 11</summary>

<p>openai.OpenAI.files.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.files.create</code></p>

</details>

<details>
<summary><strong>openai.OpenAI.moderations.create</strong> — Fixture · Section 11</summary>

<p>openai.OpenAI.moderations.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.moderations.create</code></p>

</details>

<details>
<summary><strong>delete</strong> — Fixture · Section 11</summary>

<p>openai.OpenAI.files.delete appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.files.delete</code></p>

</details>

<details>
<summary><strong>retrieve</strong> — Fixture · Section 11</summary>

<p>openai.OpenAI.models.retrieve appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.models.retrieve</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Exceptions, retry and configuration</strong> — Fixture · Section 12 · cell 26</summary>

<p>Map errors to actions: fix bad requests, stop on missing credentials, back off for rate limiting, and avoid duplicate writes. Retries are disabled for this deterministic exercise.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 12</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>with_options</strong> — Fixture · Section 12</summary>

<p>openai.OpenAI.with_options appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.with_options</code></p>

</details>

<details>
<summary><strong>get</strong> — Fixture · Section 12</summary>

<p>openai.OpenAI.get appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.get</code></p>

</details>

<details>
<summary><strong>BadRequestError</strong> — Fixture · Section 12</summary>

<p>openai.BadRequestError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.BadRequestError</code></p>

</details>

<details>
<summary><strong>RateLimitError</strong> — Fixture · Section 12</summary>

<p>openai.RateLimitError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.RateLimitError</code></p>

</details>

<details>
<summary><strong>max_retries</strong> — Fixture · Section 12</summary>

<p>openai.OpenAI.max_retries appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.max_retries</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Async calls and concurrency</strong> — Fixture · Section 13 · cell 28</summary>

<p>A separate AsyncOpenAI client owns its transport. A semaphore bounds concurrency; asyncio.gather preserves order. Notebook uses top-level await.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section 13</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>AsyncOpenAI</strong> — Fixture · Section 13</summary>

<p>openai.AsyncOpenAI appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.AsyncOpenAI</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Responses structured data, token counts and lifecycle</strong> — Fixture · Section Cell 30 · cell 30</summary>

<p>Responses may return a typed parsed object, output count metadata, and a server-side response ID. Counting requests and cancellation are mocked control-plane operations. Cancellation and deletion are NOT safe defaults for real resources.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 30</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>parse</strong> — Fixture · Section Cell 30</summary>

<p>openai.OpenAI.responses.parse appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.parse</code></p>

</details>

<details>
<summary><strong>count</strong> — Fixture · Section Cell 30</summary>

<p>openai.OpenAI.responses.input_tokens.count appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.input_tokens.count</code></p>

</details>

<details>
<summary><strong>list</strong> — Fixture · Section Cell 30</summary>

<p>openai.OpenAI.responses.input_items.list appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.input_items.list</code></p>

</details>

<details>
<summary><strong>cancel</strong> — Fixture · Section Cell 30</summary>

<p>openai.OpenAI.responses.cancel appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.cancel</code></p>

</details>

<details>
<summary><strong>delete</strong> — Fixture · Section Cell 30</summary>

<p>openai.OpenAI.responses.delete appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.delete</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Retrieval, uploads and webhooks</strong></summary>


<details>
<summary><strong>Background work and batch job semantics</strong> — Fixture · Section Cell 32 · cell 32</summary>

<p>Batch processing accepts JSON Lines inputs, not a list of raw prompts. Each request needs a unique custom ID; output joins by custom ID, not result order. Create/retrieve/cancel are mock operations.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 32</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section Cell 32</summary>

<p>openai.OpenAI.batches.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.batches.create</code></p>

</details>

<details>
<summary><strong>retrieve</strong> — Fixture · Section Cell 32</summary>

<p>openai.OpenAI.batches.retrieve appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.batches.retrieve</code></p>

</details>

<details>
<summary><strong>cancel</strong> — Fixture · Section Cell 32</summary>

<p>openai.OpenAI.batches.cancel appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.batches.cancel</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Vector store lifecycle and retrieval</strong> — Fixture · Section Cell 34 · cell 34</summary>

<p>Hosted vector stores hold files and search indexes. In a fixture, returned score/content are fabricated; the exercise demonstrates the typed request/response contract and safe lifecycle.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 34</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section Cell 34</summary>

<p>openai.OpenAI.vector_stores.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.vector_stores.create</code></p>

</details>

<details>
<summary><strong>search</strong> — Fixture · Section Cell 34</summary>

<p>openai.OpenAI.vector_stores.search appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.vector_stores.search</code></p>

</details>

<details>
<summary><strong>delete</strong> — Fixture · Section Cell 34</summary>

<p>openai.OpenAI.vector_stores.delete appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.vector_stores.delete</code></p>

</details>

<details>
<summary><strong>retrieve</strong> — Fixture · Section Cell 34</summary>

<p>openai.OpenAI.vector_stores.retrieve appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.vector_stores.retrieve</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Conversations and uploads</strong> — Fixture · Section Cell 36 · cell 36</summary>

<p>Conversation IDs refer to server-side state; inspect retention requirements before use. Uploads support multipart lifecycle and may expire. This example exercises creation/cancellation in a fake host, no files leave the process.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 36</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section Cell 36</summary>

<p>openai.OpenAI.conversations.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.conversations.create</code></p>

</details>

<details>
<summary><strong>openai.OpenAI.uploads.create</strong> — Fixture · Section Cell 36</summary>

<p>openai.OpenAI.uploads.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.uploads.create</code></p>

</details>

<details>
<summary><strong>delete</strong> — Fixture · Section Cell 36</summary>

<p>openai.OpenAI.conversations.delete appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.conversations.delete</code></p>

</details>

<details>
<summary><strong>retrieve</strong> — Fixture · Section Cell 36</summary>

<p>openai.OpenAI.conversations.retrieve appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.conversations.retrieve</code></p>

</details>

<details>
<summary><strong>cancel</strong> — Fixture · Section Cell 36</summary>

<p>openai.OpenAI.uploads.cancel appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.uploads.cancel</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Webhooks: verify before trusting payloads</strong> — Fixture · Section Cell 38 · cell 38</summary>

<p>A webhook signature authenticates the exact raw payload. This local Standard Webhooks-style fixture constructs a signature with a random-looking dummy secret and checks valid versus modified content without contacting a service.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 38</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>verify_signature</strong> — Fixture · Section Cell 38</summary>

<p>openai.OpenAI.webhooks.verify_signature appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.webhooks.verify_signature</code></p>

</details>

<details>
<summary><strong>InvalidWebhookSignatureError</strong> — Fixture · Section Cell 38</summary>

<p>openai.InvalidWebhookSignatureError appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.InvalidWebhookSignatureError</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Engineering patterns and exercises</strong></summary>


<details>
<summary><strong>Chat streaming helper and reconstruction</strong> — Fixture · Section Cell 40 · cell 40</summary>

<p>The higher-level helper manages accumulation and closes the raw stream. Inspect streaming event types and validate the final aggregate rather than reading private fields.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 40</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>stream</strong> — Fixture · Section Cell 40</summary>

<p>openai.OpenAI.chat.completions.stream appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.chat.completions.stream</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Design a retry policy locally</strong> — Fixture · Section Cell 42 · cell 42</summary>

<p>Classify failures, cap attempts, and avoid retries for errors that won&#x27;t improve. Policy simulation is intentionally separate from actual SDK retry jitter.</p>

</details>

<details>
<summary><strong>A safe prompt-to-tool design checklist</strong> — Reference · Section Cell 44 · cell 44</summary>

<p>A structured output contract protects parsing, not business logic. Reject unapproved tools or invalid arguments, handle refusal, record latency/usage without credentials, and verify side effects separately.</p>

</details>

<details>
<summary><strong>Fine-tuning job preparation and lifecycle</strong> — Fixture · Section Cell 46 · cell 46</summary>

<p>Validate JSONL training records, then exercise create, retrieve and cancel with an invented file ID. No training will happen; the fixture confirms only application request/response handling.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 46</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section Cell 46</summary>

<p>openai.OpenAI.fine_tuning.jobs.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.fine_tuning.jobs.create</code></p>

</details>

<details>
<summary><strong>retrieve</strong> — Fixture · Section Cell 46</summary>

<p>openai.OpenAI.fine_tuning.jobs.retrieve appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.fine_tuning.jobs.retrieve</code></p>

</details>

<details>
<summary><strong>cancel</strong> — Fixture · Section Cell 46</summary>

<p>openai.OpenAI.fine_tuning.jobs.cancel appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.fine_tuning.jobs.cancel</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Containers: isolate execution and inspect status</strong> — Fixture · Section Cell 48 · cell 48</summary>

<p>Containers can hold a tool execution environment. A valid resource lifecycle example is useful; do not submit executable code to remote environments in this notebook.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 48</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section Cell 48</summary>

<p>openai.OpenAI.containers.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.containers.create</code></p>

</details>

<details>
<summary><strong>retrieve</strong> — Fixture · Section Cell 48</summary>

<p>openai.OpenAI.containers.retrieve appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.containers.retrieve</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Video job metadata and retrieval</strong> — Fixture · Section Cell 50 · cell 50</summary>

<p>Video generation may take time and cost money on actual providers. This entirely local fixture illustrates queued/completed status and downloading an invented byte payload, not generation or video quality.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 50</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section Cell 50</summary>

<p>openai.OpenAI.videos.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.videos.create</code></p>

</details>

<details>
<summary><strong>retrieve</strong> — Fixture · Section Cell 50</summary>

<p>openai.OpenAI.videos.retrieve appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.videos.retrieve</code></p>

</details>

<details>
<summary><strong>download_content</strong> — Fixture · Section Cell 50</summary>

<p>openai.OpenAI.videos.download_content appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.videos.download_content</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Exercise 1: request contract verification</strong> — Notebook example · Section Cell 52 · cell 52</summary>

<p>Task: assert the client serializes a text request with the expected model and input, then prove it did not leak a secret in its JSON. Solution is executable.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 52</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Notebook example · Section Cell 52</summary>

<p>openai.OpenAI.responses.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.create</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Exercise 2: model output validator</strong> — Notebook example · Section Cell 54 · cell 54</summary>

<p>Task: reject oversized tool arguments as well as the wrong tool name. A structured schema is only one layer of validation.</p>

</details>

<details>
<summary><strong>Exercise 3: robust token budget</strong> — Fixture · Section Cell 56 · cell 56</summary>

<p>Task: check a budget before continuing an application turn. The fixture test uses count metadata rather than a paid API.</p>

</details>

<details>
<summary><strong>Exercise 4: evaluation and failure taxonomy</strong> — Fixture · Section Cell 58 · cell 58</summary>

<p>Task: implement a small expected-output harness. It evaluates the fixture pipeline only, not actual model accuracy.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 58</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>create</strong> — Fixture · Section Cell 58</summary>

<p>openai.OpenAI.responses.create appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.responses.create</code></p>

</details>

</details>

</details>

</details>

<details>
<summary><strong>Organization administration contracts</strong></summary>


<details>
<summary><strong>Part II · Strict contract coverage across the client resource tree</strong> — Fixture · Section Cell 60 · cell 60</summary>

<p>Notebook section covering Part II · Strict contract coverage across the client resource tree. Uses fixtures rather than live services.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 60</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>OpenAI</strong> — Fixture · Section Cell 60</summary>

<p>openai.OpenAI appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI</code></p>

</details>

<details>
<summary><strong>AsyncOpenAI</strong> — Fixture · Section Cell 60</summary>

<p>openai.AsyncOpenAI appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.AsyncOpenAI</code></p>

</details>

</details>

</details>

<details>
<summary><strong>admin / organization / admin_api_keys</strong> — Fixture · Section Contract 01 · cell 62</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / audit_logs</strong> — Fixture · Section Contract 02 · cell 64</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / certificates</strong> — Fixture · Section Contract 03 · cell 66</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / data_retention</strong> — Fixture · Section Contract 04 · cell 68</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / external_keys</strong> — Fixture · Section Contract 05 · cell 70</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / external_storage</strong> — Fixture · Section Contract 06 · cell 72</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / groups</strong> — Fixture · Section Contract 07 · cell 74</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / health</strong> — Fixture · Section Contract 08 · cell 76</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / invites</strong> — Fixture · Section Contract 09 · cell 78</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / api_keys</strong> — Fixture · Section Contract 10 · cell 80</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / projects</strong> — Fixture · Section Contract 11 · cell 82</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / certificates</strong> — Fixture · Section Contract 12 · cell 84</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / data_retention</strong> — Fixture · Section Contract 13 · cell 86</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / groups</strong> — Fixture · Section Contract 14 · cell 88</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / health</strong> — Fixture · Section Contract 15 · cell 90</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / hosted_tool_permissions</strong> — Fixture · Section Contract 16 · cell 92</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / model_permissions</strong> — Fixture · Section Contract 17 · cell 94</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / rate_limits</strong> — Fixture · Section Contract 18 · cell 96</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / roles</strong> — Fixture · Section Contract 19 · cell 98</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / service_accounts</strong> — Fixture · Section Contract 20 · cell 100</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / service_tier_settings</strong> — Fixture · Section Contract 21 · cell 102</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / spend_alerts</strong> — Fixture · Section Contract 22 · cell 104</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / spend_limit</strong> — Fixture · Section Contract 23 · cell 106</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / text_watermarking</strong> — Fixture · Section Contract 24 · cell 108</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / projects / users</strong> — Fixture · Section Contract 25 · cell 110</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / roles</strong> — Fixture · Section Contract 26 · cell 112</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / spend_alerts</strong> — Fixture · Section Contract 27 · cell 114</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / spend_limit</strong> — Fixture · Section Contract 28 · cell 116</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / text_watermarking</strong> — Fixture · Section Contract 29 · cell 118</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / usage</strong> — Fixture · Section Contract 30 · cell 120</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / users</strong> — Fixture · Section Contract 31 · cell 122</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / webhooks</strong> — Fixture · Section Contract 32 · cell 124</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

<details>
<summary><strong>admin / organization / workload_identity_providers</strong> — Fixture · Section Contract 33 · cell 126</summary>

<p>Administrative control-plane endpoints; verify rights separately in a real organization. Dummy admin credentials never leave this transport. Mutating actions here are fictional and are not instructions to change a real account.</p>

</details>

</details>

<details>
<summary><strong>Audio, batches and beta agents</strong></summary>


<details>
<summary><strong>audio / speech</strong> — Fixture · Section Contract 34 · cell 128</summary>

<p>Audio endpoints represent upload, transcription, translation, speech, voice metadata or consent workflow. Fake media bytes are not audible speech and any real voice use requires appropriate consent.</p>

</details>

<details>
<summary><strong>audio / transcriptions</strong> — Fixture · Section Contract 35 · cell 130</summary>

<p>Audio endpoints represent upload, transcription, translation, speech, voice metadata or consent workflow. Fake media bytes are not audible speech and any real voice use requires appropriate consent.</p>

</details>

<details>
<summary><strong>audio / translations</strong> — Fixture · Section Contract 36 · cell 132</summary>

<p>Audio endpoints represent upload, transcription, translation, speech, voice metadata or consent workflow. Fake media bytes are not audible speech and any real voice use requires appropriate consent.</p>

</details>

<details>
<summary><strong>audio / voice_consents</strong> — Fixture · Section Contract 37 · cell 134</summary>

<p>Audio endpoints represent upload, transcription, translation, speech, voice metadata or consent workflow. Fake media bytes are not audible speech and any real voice use requires appropriate consent.</p>

</details>

<details>
<summary><strong>audio / voices</strong> — Fixture · Section Contract 38 · cell 136</summary>

<p>Audio endpoints represent upload, transcription, translation, speech, voice metadata or consent workflow. Fake media bytes are not audible speech and any real voice use requires appropriate consent.</p>

</details>

<details>
<summary><strong>batches</strong> — Fixture · Section Contract 39 · cell 138</summary>

<p>Batch lifecycle methods handle jobs submitted through JSONL or supported endpoints; no actual job submitted.</p>

</details>

<details>
<summary><strong>beta / agents / automations</strong> — Fixture · Section Contract 40 · cell 140</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / agents</strong> — Fixture · Section Contract 41 · cell 142</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / agents / environments</strong> — Fixture · Section Contract 42 · cell 144</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / agents / history_stores</strong> — Fixture · Section Contract 43 · cell 146</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / agents / memory_stores</strong> — Fixture · Section Contract 44 · cell 148</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / agents / sessions</strong> — Fixture · Section Contract 45 · cell 150</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / agents / vaults</strong> — Fixture · Section Contract 46 · cell 152</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

</details>

<details>
<summary><strong>Assistants, threads, chat and realtime</strong></summary>


<details>
<summary><strong>beta / assistants</strong> — Fixture · Section Contract 47 · cell 154</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / chat</strong> — Fixture · Section Contract 48 · cell 156</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / chatkit</strong> — Fixture · Section Contract 49 · cell 158</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / realtime</strong> — Fixture · Section Contract 50 · cell 160</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / responses</strong> — Fixture · Section Contract 51 · cell 162</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / threads</strong> — Fixture · Section Contract 52 · cell 164</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / threads / messages</strong> — Fixture · Section Contract 53 · cell 166</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>beta / threads / runs</strong> — Fixture · Section Contract 54 · cell 168</summary>

<p>Legacy/beta client resources can change or be removed. These fixtures validate the pinned SDK&#x27;s methods, not access to a beta or live account.</p>

</details>

<details>
<summary><strong>chat</strong> — Fixture · Section Contract 55 · cell 170</summary>

<p>Legacy chat completion interface, persisted output and metadata operations. Ordered role messages are relevant to actual use.</p>

</details>

</details>

<details>
<summary><strong>Containers, evaluation, files and models</strong></summary>


<details>
<summary><strong>completions</strong> — Fixture · Section Contract 56 · cell 172</summary>

<p>Older text completion compatibility surface, not a recommendation over the Responses API.</p>

</details>

<details>
<summary><strong>containers</strong> — Gated · Section Contract 57 · cell 174</summary>

<p>Container metadata and file operations manage an isolated runtime. These fixtures do not run arbitrary code or execute a remote shell.</p>

</details>

<details>
<summary><strong>content_provenance_checks</strong> — Fixture · Section Contract 58 · cell 176</summary>

<p>Parse provenance-check result types from a synthetic file request; no real authenticity verification.</p>

</details>

<details>
<summary><strong>conversations</strong> — Fixture · Section Contract 59 · cell 178</summary>

<p>Conversation state, metadata and item CRUD use server-side identifiers. A real account may store conversation content; consider privacy before retaining it.</p>

</details>

<details>
<summary><strong>conversations / items</strong> — Fixture · Section Contract 60 · cell 180</summary>

<p>Conversation state, metadata and item CRUD use server-side identifiers. A real account may store conversation content; consider privacy before retaining it.</p>

</details>

<details>
<summary><strong>decisions</strong> — Fixture · Section Contract 61 · cell 182</summary>

<p>Typed decision requests and constrained response objects. Fixture probabilities are invented, not measured.</p>

</details>

<details>
<summary><strong>embeddings</strong> — Fixture · Section Contract 62 · cell 184</summary>

<p>Vector generation output for local similarity calculations; fabricated vectors not model performance.</p>

</details>

<details>
<summary><strong>evals</strong> — Fixture · Section Contract 63 · cell 186</summary>

<p>Evaluation definitions, run state and output items are asynchronous service resources. The test case asserts wire shapes only, not real evaluator quality.</p>

</details>

<details>
<summary><strong>evals / runs</strong> — Fixture · Section Contract 64 · cell 188</summary>

<p>Evaluation definitions, run state and output items are asynchronous service resources. The test case asserts wire shapes only, not real evaluator quality.</p>

</details>

<details>
<summary><strong>files</strong> — Fixture · Section Contract 65 · cell 190</summary>

<p>File metadata, byte retrieval and deletion. Synthetic file objects and data never leave the process.</p>

</details>

<details>
<summary><strong>fine_tuning / alpha</strong> — Fixture · Section Contract 66 · cell 192</summary>

<p>Job lifecycle, checkpoint permissions and grader operations; no weights trained. The API may be winding down and this fixture does not indicate availability.</p>

</details>

<details>
<summary><strong>fine_tuning / checkpoints</strong> — Fixture · Section Contract 67 · cell 194</summary>

<p>Job lifecycle, checkpoint permissions and grader operations; no weights trained. The API may be winding down and this fixture does not indicate availability.</p>

</details>

<details>
<summary><strong>fine_tuning / jobs</strong> — Fixture · Section Contract 68 · cell 196</summary>

<p>Job lifecycle, checkpoint permissions and grader operations; no weights trained. The API may be winding down and this fixture does not indicate availability.</p>

</details>

</details>

<details>
<summary><strong>Images, live APIs, safety, skills and uploads</strong></summary>


<details>
<summary><strong>images</strong> — Fixture · Section Contract 69 · cell 198</summary>

<p>Image request and edit/variation metadata; fixture strings are not valid generated artwork.</p>

</details>

<details>
<summary><strong>live</strong> — Fixture · Section Contract 70 · cell 200</summary>

<p>Session and media control-plane HTTP operations. No real calls, media transfers, SIP or WebSocket connections.</p>

</details>

<details>
<summary><strong>live / sessions</strong> — Fixture · Section Contract 71 · cell 202</summary>

<p>Session and media control-plane HTTP operations. No real calls, media transfers, SIP or WebSocket connections.</p>

</details>

<details>
<summary><strong>models</strong> — Fixture · Section Contract 72 · cell 204</summary>

<p>Model list, lookup and deletion-shaped requests. Dummy IDs are not real model availability.</p>

</details>

<details>
<summary><strong>moderations</strong> — Fixture · Section Contract 73 · cell 206</summary>

<p>Classification-shaped request and output; do not treat mock scores as safety judgments.</p>

</details>

<details>
<summary><strong>realtime / calls</strong> — Fixture · Section Contract 74 · cell 208</summary>

<p>HTTP control-plane/session-secret resource methods separate from WebSocket event conversations. Creating a mocked token never issues a live credential.</p>

</details>

<details>
<summary><strong>realtime / client_secrets</strong> — Fixture · Section Contract 75 · cell 210</summary>

<p>HTTP control-plane/session-secret resource methods separate from WebSocket event conversations. Creating a mocked token never issues a live credential.</p>

</details>

<details>
<summary><strong>realtime / translations</strong> — Fixture · Section Contract 76 · cell 212</summary>

<p>HTTP control-plane/session-secret resource methods separate from WebSocket event conversations. Creating a mocked token never issues a live credential.</p>

</details>

<details>
<summary><strong>responses</strong> — Fixture · Section Contract 77 · cell 214</summary>

<p>The modern primary generation interface; structured typed results, input counts, cancellation and compacted context. Model answer content is invented.</p>

</details>

<details>
<summary><strong>safety</strong> — Fixture · Section Contract 78 · cell 216</summary>

<p>Read synthetic safety alerts/cases only; a fixture does not establish eligibility or expose actual incident data.</p>

</details>

<details>
<summary><strong>skills / content</strong> — Fixture · Section Contract 79 · cell 218</summary>

<p>Versioned skills and resources can contain executable instructions in the real system. Here all request/response values are invented; no external code executes.</p>

</details>

<details>
<summary><strong>skills</strong> — Fixture · Section Contract 80 · cell 220</summary>

<p>Versioned skills and resources can contain executable instructions in the real system. Here all request/response values are invented; no external code executes.</p>

</details>

<details>
<summary><strong>skills / versions</strong> — Fixture · Section Contract 81 · cell 222</summary>

<p>Versioned skills and resources can contain executable instructions in the real system. Here all request/response values are invented; no external code executes.</p>

</details>

<details>
<summary><strong>uploads</strong> — Fixture · Section Contract 82 · cell 224</summary>

<p>File uploads, part transfer and completion or cancellation. A file-like sample is synthetic; no personal file is read.</p>

</details>

<details>
<summary><strong>uploads / parts</strong> — Fixture · Section Contract 83 · cell 226</summary>

<p>File uploads, part transfer and completion or cancellation. A file-like sample is synthetic; no personal file is read.</p>

</details>

</details>

<details>
<summary><strong>Vector stores, video and webhooks</strong></summary>


<details>
<summary><strong>vector_stores</strong> — Fixture · Section Contract 84 · cell 228</summary>

<p>Create/index/retrieve/delete file and file-batch metadata, plus search. Mock search scores are invented; status completed does not imply content quality.</p>

</details>

<details>
<summary><strong>vector_stores / file_batches</strong> — Fixture · Section Contract 85 · cell 230</summary>

<p>Create/index/retrieve/delete file and file-batch metadata, plus search. Mock search scores are invented; status completed does not imply content quality.</p>

</details>

<details>
<summary><strong>vector_stores / files</strong> — Fixture · Section Contract 86 · cell 232</summary>

<p>Create/index/retrieve/delete file and file-batch metadata, plus search. Mock search scores are invented; status completed does not imply content quality.</p>

</details>

<details>
<summary><strong>videos</strong> — Fixture · Section Contract 87 · cell 234</summary>

<p>SDK compatibility only; the installed SDK warns the Sora API was scheduled to shut down in September 2026. Mock metadata or bytes are not a generated video.</p>

</details>

<details>
<summary><strong>webhooks</strong> — Fixture · Section Contract 88 · cell 236</summary>

<p>Manage endpoint metadata and event configuration. No real outbound webhook or secret rotation; local signature validation is covered later.</p>

</details>

</details>

<details>
<summary><strong>Helpers and coverage ledger</strong></summary>


<details>
<summary><strong>Part III · Multi-operation helpers and real local logic</strong> — Fixture · Section Cell 238 · cell 238</summary>

<p>Notebook section covering Part III · Multi-operation helpers and real local logic. Uses fixtures rather than live services.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 238</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>AsyncOpenAI</strong> — Fixture · Section Cell 238</summary>

<p>openai.AsyncOpenAI appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.AsyncOpenAI</code></p>

</details>

<details>
<summary><strong>OpenAI</strong> — Fixture · Section Cell 238</summary>

<p>openai.OpenAI appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Part IV · Exact coverage ledger and searchable SDK index</strong> — Gated · Section Cell 242 · cell 242</summary>

<p>Use the filters to inspect exact method signatures, input examples and parsed response fixtures, or export the ledger. The counts are derived after tests, not asserted from a static hand-written list.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 242</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>AsyncOpenAI</strong> — Gated · Section Cell 242</summary>

<p>openai.AsyncOpenAI appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.AsyncOpenAI</code></p>

</details>

<details>
<summary><strong>close</strong> — Gated · Section Cell 242</summary>

<p>openai.AsyncOpenAI.close appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.AsyncOpenAI.close</code></p>

</details>

</details>

</details>

<details>
<summary><strong>Package exports and interface boundaries</strong> — Notebook example · Section Cell 246 · cell 246</summary>

<p>Notebook section covering Package exports and interface boundaries. Follow the linked notebook for worked examples and exact evidence.</p>

<details>
<summary><strong>API symbols in examples</strong> — Section Cell 246</summary>

<p>Selected imported or resolved library symbols appearing in source code; not a claim each is independently tested.</p>

<details>
<summary><strong>close</strong> — Notebook example · Section Cell 246</summary>

<p>openai.OpenAI.close appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.close</code></p>

</details>

<details>
<summary><strong>is_closed</strong> — Notebook example · Section Cell 246</summary>

<p>openai.OpenAI.is_closed appears in the example code for this section. Inspect the notebook for arguments, outputs and execution mode.</p>
<p><code>openai.OpenAI.is_closed</code></p>

</details>

</details>

</details>

</details>

</details>

## Reproducibility and scope

- Notebook SHA-256: `cc84151a2fc1d24d31e3ec2619904ff8d1c0f82c7feb5c2100f57bed2280f4d2`
- Offline HTML SHA-256: `46a6359e6340a5ea94dd6c87bd9152617de04226f32003dbb7156ef4ba38fd48`
- Project validation: 13 deterministic CPU tests passed; no outbound connection permitted by tests.
- No repository-wide license is declared here. Existing package licenses are governed by their upstream terms; consult those terms separately.
- The notebook and map teach the pinned release. New library versions can change behavior.
