# ATS & Recruiter Review — Resume C (Python Backend & AI Engineer, hybrid)

File: `docs/resume/out/Aman_Nikumb_Resume_Python_AI_Engineer.pdf` (1 page, A4, Editorial Serif)
Upload copy: `docs/resume/submit/Aman_Nikumb_Resume_AI_Engineer.pdf`
Source: `docs/resume/latex/Aman_Nikumb_Resume_Python_AI_Engineer.tex` + `docs/resume/latex/amanresume.sty`
Target roles: AI Engineer / Applied AI / GenAI Engineer and LLM Engineer, **and** Python-backend roles
that emphasise LLM / RAG / agents / MCP.
Keyword basis: `docs/resume/jd-research/python-backend-and-ai-engineer.md` and
`jd-research/python-backend-and-data-engineer.md`.
Revision: 2026-12-03. New variant; AI claims trace to `master-profile.md` (USER-5, 2026-12-03).

## Estimated ATS scores — scored separately per role family

A hybrid resume cannot have one score, because the required-skill list differs by family. Both figures
use the Resume Tailor plugin's formula (`references/ats-rules.md`) and both are **estimates, not
guarantees**.

| Role family | Required | Nice-to-have | Quantification | Sections | Distribution | **Score** |
|---|---|---|---|---|---|---|
| AI / LLM Engineer | 14/16 = 88% | 6/8 = 75% | 45% | 100% | 100% | **79%** |
| Python / FastAPI Backend Engineer | 17/19 = 89% | 4/8 = 50% | 45% | 100% | 100% | **75%** |

AI: `0.4(0.88) + 0.2(0.75) + 0.2(0.45) + 0.1 + 0.1 = 0.352 + 0.150 + 0.090 + 0.200 = 0.79`. The two
"required" misses are LangChain/LlamaIndex and a formal evaluation/guardrails practice — both genuinely
absent from the candidate's own work (see gaps). MCP, a built multi-agent system, SSE streaming, context
compression, text-to-SQL and an LLM-grounded RAG pipeline carry the nice-to-have column.

Backend: `0.4(0.89) + 0.2(0.50) + 0.2(0.45) + 0.1 + 0.1 = 0.356 + 0.100 + 0.090 + 0.200 = 0.75`. Same
backend base as Resume B; OAuth, Kafka, WebSockets and Flask remain the unused extras.

Neither number credits job-title alignment, which the plugin's research note puts at roughly a 3.5x
interview-rate increase. The headline carries *Python*, *Backend*, *AI Engineer*, *LLM*, *RAG* and
*Agentic AI*, so practical shortlisting odds sit above both figures for the AI families.

## Keyword coverage

### AI / LLM / agentic
| Requirement | Where it appears | Status |
|---|---|---|
| LLM application development | Summary, current role (AI concierge), HireBeacon | Match |
| RAG / retrieval | RAG & Retrieval skills; HireBeacon bullet (embeddings → pgvector top-25 → grounded rationale) | Match |
| Vector database | Skills (pgvector); HireBeacon | Match (pgvector only) |
| Embeddings | Skills, HireBeacon (MiniLM 384-dim) | Match |
| AI agents / Agentic AI | Headline, Summary, Skills, current role | Match |
| Multi-agent orchestration | Skills, current role (supervisor + sub-agents, agents-as-tools) | Match |
| Tool / function calling | Skills, current role | Match |
| MCP (Model Context Protocol) | Headline-adjacent skills group, Summary, current role (FastMCP server + clients) | Match (strong differentiator) |
| Prompt engineering | Skills | Match |
| LLM provider APIs | Amazon Bedrock + Claude (current role); Groq, Gemini (HireBeacon) | Match (Bedrock-centric) |
| LLM context compression | Skills, current role | Match |
| Text-to-SQL | Skills, current role (validated read-only DuckDB) | Match |
| Model / retrieval evaluation | — | **Gap** — present in the Odynn codebase but not the candidate's work; not claimed |
| Guardrails / safety | — | **Gap** — same; not claimed |
| LangChain / LlamaIndex | Absent | **Gap** — not used (stack is Bedrock + Strands); not claimed |
| OpenAI / Anthropic SDK (direct), Pinecone/FAISS, fine-tuning | Absent | **Gap** — not used; not claimed |

### Backend / application development
Python, FastAPI, Django/DRF, REST, microservices, asyncio, Pydantic, SQLAlchemy, Celery, RabbitMQ,
Redis + caching (40%+), JWT auth, Docker, GitHub Actions CI, Pytest, AWS, PostgreSQL, MongoDB,
DynamoDB — all present in skills and bullets. Unchanged gaps: OAuth, Kafka, WebSockets, Flask.

### Measured balance
Counting occurrences in the compiled PDF (raw text): **96 AI-cluster hits vs 68 backend-cluster hits**,
roughly a 58:42 AI lean. Deliberate — unlike Resume A (backend-led) and Resume B (balanced), this
variant foregrounds AI while keeping a substantial backend footprint for the "Python backend with AI"
screens.

## How the balance was built

- **Headline** carries every title phrase that matters: "Python Backend & AI Engineer | LLM, RAG &
  Agentic AI".
- **AI leads the skills block** — three AI groups (AI & LLM Engineering; MCP & Agent Tooling; RAG &
  Retrieval) before Backend and Data, so Python + LLM + RAG + MCP all sit in the first third of the page.
- **The current role foregrounds the AI/platform track**; the earlier role carries the two-year backend
  base. HireBeacon leads the projects as the RAG proof; XBRL adds async-FastAPI and testing depth.
- **Nothing was invented to fill a gap.** Where an in-demand AI keyword has no evidence (LangChain,
  managed vector DBs, fine-tuning, OpenAI/Anthropic SDKs), it is absent.

## Recruiter view

**Works well**
- An AI screener sees RAG, MCP, multi-agent, Amazon Bedrock, Strands, pgvector and embeddings in the
  first three skill lines, then a current role that *builds* a multi-agent system and an MCP tool server
  — not just "used an LLM API."
- A production **MCP tool server** and a **multi-agent** Bedrock system are rare, concrete signals;
  MCP-server builders are a small minority of the 2026 workforce.
- HireBeacon is a genuine end-to-end **RAG** pipeline (skill extraction → embeddings → pgvector top-25 →
  grounded rationale), which is exactly the "build a RAG app over your own data" proof the ATS guides
  ask for.
- Two years of real Python backend sit underneath, with a caching metric and strong testing (336 / 135).

**Honest weaknesses a hiring manager will probe**
- **Attribution.** The Odynn work was a team effort; git authorship is under teammates/vendor, and the
  candidate did not build the eval framework, memory strategy, guardrail classifier or IaC/CI. Be ready
  to state precisely which components are yours: the governance backend, the multi-agent + MCP server,
  and the streaming / context-compression / text-to-SQL work.
- **AI tenure is short** — ~6 months at the employer, about a year once HireBeacon's 2026 LLM work is
  counted. The resume says "over the past year" and attaches no hard duration; keep that framing.
- **No LangChain, no managed vector DB, no fine-tuning, no OpenAI/Anthropic SDK.** The stack is
  Bedrock-centric; name that as a strength for AWS/Bedrock roles rather than apologising for it.
- **No AI-side metrics** — no latency, token-cost, retrieval-quality or eval numbers on the agent work
  (the candidate did not own evaluation). Backend metrics (40%+, ~70%) carry the quantification column.

## Gaps worth closing
1. **One AI metric you own** — e.g. the MCP tool count (24), the number of agents/sub-agents, or a
   latency/throughput figure for the streaming layer or the control-plane proxy. AI screens look for a
   concrete number on the agent work.
2. **A retrieval-quality or match-quality number for HireBeacon** — top-k precision, match acceptance,
   or embedding corpus size — to quantify the RAG bullet.
3. **Name the Bedrock models explicitly** if a posting is AWS-centric (Claude Sonnet via Bedrock) — it
   turns the "Bedrock-only" gap into a targeted match.
4. **Decide the interview story for personal-vs-team scope on Odynn** before sending — it is the first
   thing a strong interviewer will test.
5. When a specific posting really matters, **re-tailor rather than sending the hybrid** — pull the exact
   framework names it lists (LangGraph, a managed vector DB, an eval tool) only if you can defend them.