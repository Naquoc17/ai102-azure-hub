# P2 — Data Ingestion (6 Questions)

> **Build Phase:** P2 — Extract text from documents and images using Document Intelligence and OCR  
> **Linked code:** `src/modules/document_ingestion/`  
> **Questions:** CQ073, CQ004, CQ011, CQ024, CQ036, CQ071

> ⏳ This file will be populated when you reach P2 in your AI-102 study.
> Complete P1 first — infrastructure must be deployed before this module.

## Module Goal

Build the document ingestion pipeline for Fabrikam:
- Extract text from invoices, receipts, and business cards using Document Intelligence prebuilt models
- OCR pipeline for scanned documents using AI Vision Read API
- Async polling pattern for long-running read operations

## Implementation Checklist (complete after studying P2 questions)

- [ ] Study 6 questions and answer with explanations
- [ ] Implement `src/modules/document_ingestion/client.py`
- [ ] Add `POST /documents/analyze` endpoint (router.py)
- [ ] Add Bicep for Document Intelligence resource (if needed beyond multi-service)
- [ ] Update Resources Tracker
