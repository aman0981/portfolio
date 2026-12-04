# JD Research — hybrid target: AI / LLM Engineer + Python / FastAPI Backend Engineer

Resume C (the `ai-engineer` variant) is backend-led but foregrounds AI/LLM engineering. It must
survive keyword screens for three overlapping role families:

1. AI Engineer / Applied AI Engineer / GenAI Engineer
2. LLM Engineer / LLM Application Engineer
3. Python Backend Engineer (with AI) / Python Developer

Backend requirements are already catalogued in
[`python-backend-and-data-engineer.md`](python-backend-and-data-engineer.md). This file adds the
AI/LLM side, gathered 2026-12-03, and records how the two sets are balanced.

## Sources (AI / LLM / agentic)
- Aggregated AI-Engineer postings (EY "AI Engineer — LLMs, Agents & RAG"; freehire "AI Engineer —
  LLM/RAG" and "LLM & AI Agent"; SAI Systems "AI Agents Engineer (LLM/OpenAI/RAG)"), 2026: ~2 years in
  LLM applications, information retrieval, RAG, AI agents or AI application development; hands-on RAG
  design and pipelines; vector databases; evaluation of retrieval quality and hallucination
  mitigation; agent frameworks and tool calling / multi-step orchestration; AI/ML evaluation, testing,
  observability; guardrails, validation and failure handling; Python + FastAPI; cloud (AWS).
- Indian-market postings (Turing, Cutshort, Foundit, adesso India "Python Developer — GenAI & Agentic
  Frameworks"): FastAPI/Flask services; REST APIs; vector database; prompt engineering; microservices;
  LangChain/LangGraph most-named, with Semantic Kernel, Haystack, LlamaIndex, AutoGen; RAG depth
  (retrieval, reranking, context assembly, embeddings, chunking); Docker/CI-CD; **MCP and A2A** and
  **agentic AI** named as rising/senior differentiators.
- ATS-keyword guides (ResumeAdapter "AI Engineer Resume Keywords 2026", ResumeGeni): top-10 keywords
  are RAG, LangChain/LlamaIndex, vector DBs, OpenAI/Anthropic APIs, Python (FastAPI), prompt
  engineering, multi-agent systems, fine-tuning (LoRA), Docker/K8s, model evaluation. Advice: name the
  exact tools a posting asks for; put Python + LLM APIs + a RAG framework in the first third of the
  page; back keywords with a real project (a RAG app with a vector DB, an eval harness, a deployed API).
- MCP-specific sources (ZipRecruiter MCP listings, Second Talent "MCP Engineer"): MCP appears in
  agentic-AI postings (Agentic AI Engineer, LLM Engineer, AI Platform Engineer, Applied AI Engineer);
  engineers who can build MCP servers are still a small minority of the workforce as of 2026.

## Combined keyword set and coverage

### AI / LLM / agentic
| Requirement | Candidate coverage | Status |
|---|---|---|
| LLM application development | Odynn multi-agent concierge; HireBeacon LLM pipeline | Match |
| RAG / retrieval | HireBeacon: skill-extraction → MiniLM embeddings → pgvector top-25 → grounded rationale | Match |
| Vector database | pgvector (HireBeacon) | Match (pgvector; no managed vector DB) |
| Embeddings | Sentence-Transformers MiniLM 384-dim (HireBeacon) | Match |
| AI agents / Agentic AI | Strands multi-agent supervisor + sub-agents (agents-as-tools), Odynn | Match |
| Multi-agent orchestration | Supervisor routing to booking/support sub-agents | Match |
| Tool / function calling | Agent tools over MCP; Odynn | Match |
| MCP (Model Context Protocol) | FastMCP tool server (24 tools) + MCP clients, Odynn | Match (strong, differentiator) |
| Prompt engineering | Agent/sub-agent prompts, Odynn | Match |
| LLM provider APIs | Amazon Bedrock (Claude); Groq, Gemini (HireBeacon) | Match (Bedrock-centric) |
| Model/retrieval evaluation | Present in the Odynn codebase but **not the candidate's work** | Gap (not claimed) |
| Guardrails / safety | Present in the Odynn codebase but **not the candidate's work** | Gap (not claimed) |
| LangChain / LlamaIndex | Not used (stack is Bedrock + Strands) | Gap (not claimed) |
| OpenAI / Anthropic SDK (direct) | Not used (models via Bedrock) | Gap (not claimed) |
| Pinecone / Weaviate / FAISS | Not used (pgvector only) | Gap (not claimed) |
| Fine-tuning / LoRA / quantization | Not used | Gap (not claimed) |

### Backend / application development (carried over)
Python 3, FastAPI, Django/DRF, REST API design, microservices, async (asyncio), Pydantic, SQLAlchemy,
Celery, RabbitMQ, Redis + caching, JWT auth, Docker, GitHub Actions CI, Pytest, AWS, PostgreSQL,
MongoDB, DynamoDB — all Match. Full table in
[`python-backend-and-data-engineer.md`](python-backend-and-data-engineer.md). Still absent and
unclaimed: OAuth, Kafka, WebSockets, Flask.

## Balancing rules applied to Resume C

- **Headline carries the title phrases.** "Python Backend & AI Engineer" matches *Python*, *Backend
  Engineer* and *AI Engineer*; "LLM, RAG & Agentic AI" sits beside it for the AI keyword screens.
- **AI leads the skills block.** Three AI-focused groups (AI & LLM Engineering; MCP & Agent Tooling;
  RAG & Retrieval) come first, so Python + LLM + RAG + MCP all sit in the first third of the page,
  which the ATS guides say is where a scanner looks.
- **The current role foregrounds the AI/platform track**; the earlier role carries the ~2-year backend
  base. HireBeacon leads the projects as the RAG proof.
- **Nothing is invented to balance.** Where an in-demand AI keyword has no evidence (LangChain,
  managed vector DBs, fine-tuning, OpenAI/Anthropic SDKs), it is simply absent.

## Honest trade-off

The hottest AI ATS keywords — LangChain, a managed vector DB, fine-tuning — are genuinely not in the
candidate's work, so this resume will lose a pure keyword-count screen to a candidate who has shipped
them. What it offers instead is unusually strong and specific: a production **MCP tool server** and a
**multi-agent** system on Bedrock (MCP-server builders are a small minority of the 2026 workforce), a
real **RAG** pipeline on pgvector, and two years of production Python backend underneath. The stack is
**Bedrock-centric**, which fits "AWS GenAI / Bedrock" postings best and should be named explicitly.
Two scope honesties carry into interviews: AI tenure at the employer is ~6 months (about a year once
HireBeacon's 2026 LLM work is counted), and the Odynn work was a team effort — the candidate should be
ready to distinguish the components he built (governance backend; multi-agent + MCP server; streaming,
compression, text-to-SQL) from those he did not (eval framework, memory strategy, guardrail
classifier, IaC/CI). For a role that matters, re-tailor rather than sending the hybrid.
