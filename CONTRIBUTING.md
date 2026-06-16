# Contributing to ai102-azure-hub

This project is a personal AI-102 study companion. Contributions are welcome if you're also studying for AI-102 or want to improve the platform.

## How to Add a Module

Each module follows the same pattern:

```
src/modules/{module_name}/
├── __init__.py
├── client.py      ← Azure SDK client factory (uses DefaultAzureCredential)
├── models.py      ← Pydantic request/response schemas
└── router.py      ← FastAPI endpoints
```

1. Implement `client.py` using `src/shared/auth.get_credential()`
2. Add Pydantic models in `models.py`
3. Implement endpoints in `router.py`
4. Uncomment the router in `src/api/main.py`
5. Add a Bicep module in `infrastructure/modules/` if the module needs its own Azure resource
6. Update the corresponding `exam_scenarios/P{n}_topic.md` with question-to-code links

## Exam Comment Convention

Every Azure SDK call should have an exam comment linking it to the question that motivated it:

```python
# Exam: CQ031 — table projection → Power BI
# Exam: CQ057 — custom subdomain required for AAD token auth
```

## Code Style

- Python 3.11+
- Type hints everywhere
- No hardcoded keys — use `src/shared/auth.get_secret()` or `DefaultAzureCredential`
- One FastAPI router per module
- Pydantic models for all request/response bodies

## Testing

```bash
pytest tests/unit/          # unit tests (no Azure calls)
pytest tests/integration/   # requires deployed Azure resources
```

## Resource Cleanup

Always delete Azure resources after testing. Update the Resources Tracker.
