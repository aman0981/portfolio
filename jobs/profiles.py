"""Resume keyword profiles for job matching (deterministic, no ML / no LLM).

Each of Aman's three resume variants (A / B / C) is modelled as a weighted keyword
profile built from `docs/resume/jd-research/*.md` and `docs/resume/master-profile.md`.

IMPORTANT — only skills Aman actually has go in these profiles. The master-profile's
"Still NOT claimable" lists (Scrapy, Kafka, Airflow, Snowflake, Spark SQL, LangChain,
Pinecone, fine-tuning, OpenAI/Anthropic SDK, ...) are deliberately ABSENT, so a job that
demands them simply earns no extra credit. The match percentage therefore reflects genuine
fit, never an inflated keyword overlap.

A job's match % against a variant = 0.75 * (weighted coverage of REQUIRED skills)
                                  + 0.25 * (weighted coverage of PREFERRED skills),
computed in match.py. The best-scoring variant is the resume to send (A/B/C routing from
docs/resume/submit/README.md).
"""
from __future__ import annotations

# ---------------------------------------------------------------------------
# Canonical keyword -> surface forms that may appear in a job description.
# Matching (see match.py) is whole-word / phrase based on a space-normalised blob,
# so single-token forms like "rag" match the WORD "rag", never "storage"/"fragment".
# Short/ambiguous bare tokens (go, rest, agent, prompt, spark) are expressed only as
# safe phrases to avoid false positives ("user agent", "interest", "promptly", ...).
# ---------------------------------------------------------------------------
KEYWORDS: dict[str, tuple[str, ...]] = {
    # --- shared backend core ---
    "Python": ("python",),
    "FastAPI": ("fastapi", "fast api"),
    "Django": ("django",),
    "DRF": ("drf", "django rest framework"),
    "REST API": ("rest api", "rest apis", "restful", "restful api"),
    "Microservices": ("microservice", "microservices"),
    "PostgreSQL": ("postgresql", "postgres", "psql"),
    "MongoDB": ("mongodb", "mongo"),
    "Redis": ("redis",),
    "Celery": ("celery",),
    "RabbitMQ": ("rabbitmq", "rabbit mq", "message queue", "message broker"),
    "asyncio": ("asyncio", "async io", "asynchronous programming", "async await"),
    "SQLAlchemy": ("sqlalchemy", "orm"),
    "Pydantic": ("pydantic",),
    "SQL": ("sql",),
    "Docker": ("docker", "containerization", "containerized", "container"),
    "Git": ("git", "github", "gitlab", "version control"),
    "CI/CD": ("ci cd", "cicd", "continuous integration", "continuous delivery"),
    "Pytest": ("pytest", "unit testing", "integration testing", "test coverage"),
    "JWT/Auth": ("jwt", "json web token", "oauth", "authentication", "authorization"),
    "AWS": ("aws", "amazon web services", "ec2", "ecr", "eks", "s3 bucket", "lambda", "cloudwatch"),
    "Golang": ("golang", "go lang"),
    "Elasticsearch": ("elasticsearch", "opensearch", "elastic search"),
    "Pandas": ("pandas", "numpy"),
    "Rate Limiting": ("rate limiting", "rate limit", "throttling"),
    "Caching": ("caching", "cache"),
    "Webhooks": ("webhook", "webhooks", "event driven", "event-driven"),

    # --- web scraping / extraction (Variant A) ---
    "Web Scraping": ("web scraping", "scraping", "scrape", "web crawling", "crawler",
                     "crawling", "data extraction", "data scraping"),
    "Playwright": ("playwright",),
    "Requests/HTTP": ("requests", "http client", "httpx"),
    "BeautifulSoup": ("beautifulsoup", "beautiful soup", "bs4"),
    "Selenium": ("selenium", "seleniumbase"),
    "Browser Automation": ("browser automation", "headless browser", "headless chrome"),
    "Anti-bot handling": ("anti-bot", "anti bot", "bot detection", "captcha", "cloudflare",
                          "akamai", "datadome", "kasada", "proxy", "proxies"),
    "HTML/CSS parsing": ("html parsing", "css selector", "xpath", "dom parsing", "html css"),
    "Automation": ("automation engineer", "process automation", "data automation"),

    # --- data engineering (Variant B) ---
    "PySpark": ("pyspark", "py spark"),
    "Spark": ("apache spark", "spark sql", "spark job"),
    "Databricks": ("databricks",),
    "Delta Lake": ("delta lake", "delta table"),
    "Medallion/Lakehouse": ("medallion", "lakehouse", "bronze silver gold", "data lake"),
    "ETL/ELT": ("etl", "elt", "data pipeline", "data pipelines", "data ingestion",
                "ingestion pipeline"),
    "Data Modeling": ("data modeling", "data modelling", "data warehouse", "warehousing",
                      "dimensional model", "star schema"),
    "Data Quality": ("data quality", "data validation", "reconciliation", "data cleansing"),

    # --- AI / LLM (Variant C) ---
    "LLM": ("llm", "llms", "large language model", "large language models", "genai",
            "gen ai", "generative ai"),
    "RAG": ("rag", "retrieval augmented", "retrieval-augmented"),
    "Embeddings": ("embedding", "embeddings", "sentence transformers", "minilm"),
    "Vector DB": ("vector database", "vector db", "pgvector", "vector search", "vector store",
                  "pinecone", "weaviate", "faiss", "qdrant", "chroma", "milvus"),
    "Semantic Search": ("semantic search", "semantic matching", "similarity search"),
    "AI Agent": ("ai agent", "ai agents", "agentic", "autonomous agent", "llm agent"),
    "Multi-Agent": ("multi-agent", "multi agent", "multiagent", "agent orchestration"),
    "MCP": ("mcp", "model context protocol"),
    "Prompt Engineering": ("prompt engineering", "prompting", "system prompt", "few-shot",
                           "few shot", "chain of thought"),
    "Amazon Bedrock": ("amazon bedrock", "aws bedrock", "bedrock"),
    "Claude/Anthropic": ("claude", "anthropic"),
    "Strands": ("strands",),
    "Tool Calling": ("tool calling", "function calling", "tool use", "tool-calling"),
    "LLM APIs": ("groq", "gemini", "openai api", "google ai", "llm api", "llm apis",
                 "llm integration"),
    "Text-to-SQL": ("text-to-sql", "text to sql"),
    "DuckDB": ("duckdb",),
    "DynamoDB": ("dynamodb", "dynamo db"),
    "Fine-tuning": ("fine-tuning", "fine tuning", "lora", "model training"),

    # --- role-title signals (help route to the right resume) ---
    "title:backend": ("backend engineer", "backend developer", "python developer",
                      "python engineer", "software engineer", "sde", "software development engineer"),
    "title:scraping": ("scraping engineer", "crawler engineer", "data extraction engineer",
                       "automation engineer", "web scraping"),
    "title:data": ("data engineer", "etl engineer", "data platform engineer", "analytics engineer"),
    "title:ai": ("ai engineer", "ml engineer", "machine learning engineer", "llm engineer",
                 "gen ai engineer", "genai engineer", "applied ai", "ai/ml engineer"),
}

# Weights
W_REQUIRED = 3.0
W_PREFERRED = 1.0

# ---------------------------------------------------------------------------
# The three resume variants. Each lists canonical keyword names (keys of KEYWORDS).
# "required" = core identity of the variant; "preferred" = supporting/bonus skills.
# Routing labels match docs/resume/submit/README.md.
# ---------------------------------------------------------------------------
PROFILES: dict[str, dict] = {
    "A": {
        "label": "Resume A — Backend + Web Scraping",
        "file": "Aman_Nikumb_Resume.pdf",
        "required": [
            "title:backend", "title:scraping",
            "Python", "FastAPI", "Django", "REST API", "Microservices",
            "Web Scraping", "Playwright", "Requests/HTTP", "BeautifulSoup",
            "Browser Automation", "Anti-bot handling", "HTML/CSS parsing",
            "PostgreSQL", "MongoDB", "Redis", "Celery", "Docker", "Git", "Golang",
        ],
        "preferred": [
            "Selenium", "Automation", "Pandas", "Elasticsearch", "AWS", "Pydantic",
            "SQLAlchemy", "Pytest", "Rate Limiting", "Caching", "Webhooks", "SQL", "asyncio",
        ],
    },
    "B": {
        "label": "Resume B — Python Backend + Data Engineer",
        "file": "Aman_Nikumb_Resume_Python_Engineer.pdf",
        "required": [
            "title:backend", "title:data",
            "Python", "SQL", "PySpark", "Databricks", "Delta Lake", "Medallion/Lakehouse",
            "ETL/ELT", "Data Quality", "FastAPI", "Django", "REST API",
            "PostgreSQL", "MongoDB", "Redis", "Docker", "Git", "Pandas",
        ],
        "preferred": [
            "Spark", "Data Modeling", "Elasticsearch", "Celery", "RabbitMQ", "asyncio",
            "SQLAlchemy", "Pydantic", "Pytest", "AWS", "Caching", "Microservices",
        ],
    },
    "C": {
        "label": "Resume C — Python Backend + AI Engineer",
        "file": "Aman_Nikumb_Resume_AI_Engineer.pdf",
        "required": [
            "title:ai", "title:backend",
            "Python", "FastAPI", "LLM", "RAG", "Embeddings", "Vector DB", "Semantic Search",
            "AI Agent", "Multi-Agent", "MCP", "Prompt Engineering", "Amazon Bedrock",
            "Claude/Anthropic", "Tool Calling", "REST API", "PostgreSQL", "Docker", "Git",
        ],
        "preferred": [
            "Strands", "LLM APIs", "Text-to-SQL", "DuckDB", "DynamoDB", "Redis",
            "SQLAlchemy", "Pydantic", "Pytest", "AWS", "Elasticsearch", "asyncio",
        ],
    },
}

VARIANTS = ("A", "B", "C")
