# Azure AI Hub — Fabrikam AI Platform

A production-grade, modular Azure AI platform covering all AI-102 exam domains.
Built as a study companion for the **AI-102: Designing and Implementing a Microsoft Azure AI Solution** certification.

## What is This?

Fabrikam, a fictional enterprise company, is modernizing its operations using Azure AI.
This platform demonstrates how to integrate all major Azure AI services into a cohesive, secure, and observable system.

Each module maps directly to a group of AI-102 exam questions — so you build the platform while learning the exam material.

## Architecture

```
Client (Postman / demo UI / cURL)
            │
            ▼
    ┌─────────────────────────────────────┐
    │   FastAPI Backend  (src/api/)       │
    │   8 routers, 1 per module           │
    └──┬──────┬──────┬──────┬────────────┘
       │      │      │      │
   doc-intel  search  lang   conv-ai
                │      │
            gen-ai  vision/speech
                │
            safety/monitoring
                │
                ▼
    Azure AI Services (per module)
                │
                ▼
    ┌────── Shared Infrastructure ──────┐
    │  Azure Key Vault                  │
    │  User-Assigned Managed Identity   │
    │  Azure Storage Account            │
    │  Application Insights             │
    └───────────────────────────────────┘
```

## Modules

| Module | AI-102 Build Phase | Azure Services |
|--------|--------------------|----------------|
| `01-infrastructure` | P1 — Infrastructure & Security (24 exam Qs) | Key Vault, Managed Identity, ACR, Monitor |
| `02-document-ingestion` | P2 — Data Ingestion (6 Qs) | Document Intelligence, AI Vision OCR |
| `03-knowledge-search` | P3 — Knowledge Base (19 Qs) | AI Search, Cognitive Skillsets, Knowledge Store |
| `04-language-intelligence` | P4 — Language Processing (4 Qs) | AI Language (Sentiment, NER, Q&A) |
| `05-conversational-ai` | P5 — Conversational Layer (12 Qs) | CLU, Bot Framework |
| `06-generative-ai` | P6 — Generative AI (3 Qs) | Azure OpenAI (GPT-4o, DALL-E, Embeddings) |
| `07-vision-media` | P7 — Specialized Services (27 Qs) | AI Vision, Custom Vision, Face, Video Indexer, Speech |
| `08-safety-monitoring` | P8 — Monitoring & Safety (6 Qs) | Content Safety, Anomaly Detector |

## Quick Start

### Prerequisites

- Python 3.11+
- Azure CLI (`az login`)
- Azure subscription with AI services quota
- [Bicep CLI](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/install)

### 1. Deploy shared infrastructure

```bash
az deployment sub create \
  --location eastus \
  --template-file infrastructure/main.bicep \
  --parameters infrastructure/parameters/dev.bicepparam
```

### 2. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment

```bash
cp .env.example .env
# Edit .env with your Key Vault URL
```

### 4. Run the API

```bash
uvicorn src.api.main:app --reload
```

Open `http://localhost:8000/docs` for the Swagger UI.

## Authentication

All modules use `DefaultAzureCredential` (see `src/shared/auth.py`):

- **Local development:** `az login` in terminal
- **Azure (production):** User-Assigned Managed Identity (`id-ai102-hub`)

No API keys in code or environment variables — all secrets in Azure Key Vault.

## Study Workflow

See [`exam_scenarios/`](exam_scenarios/) for the question-to-code mapping.
Each file covers one build phase with real exam questions linked to the corresponding code.

## Cost Management

See [`AI-102-AzureAIHub-Resources-Tracker.md`](../AI-102%20-%20Designing%20and%20Implementing%20Azure%20AI%20Solutions/AI-102-AzureAIHub-Resources-Tracker.md) in the Obsidian vault for resource tracking.

**Free tiers used by default.** Azure OpenAI and Azure AI Search Basic are the only costly services — see exam_scenarios/P6 and P3 for Learn Sandbox alternatives.

## License

MIT — free to use for study and portfolio purposes.
