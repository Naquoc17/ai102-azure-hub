"""
Application Insights telemetry — AI-102 L04 pattern.

Structured logging: every AI service call logs operation name, duration, module, success/failure.
This mirrors what Azure Monitor captures via Diagnostic Settings.
"""
import logging
import time
from contextlib import contextmanager
from typing import Any

from .config import get_settings

logger = logging.getLogger("ai102_hub")


def configure_logging() -> None:
    settings = get_settings()
    level = getattr(logging, settings.log_level.upper(), logging.INFO)
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
    )
    # Exam: CQ033 — Diagnostic settings → Log Analytics workspace captures these logs in Azure
    if settings.applicationinsights_connection_string:
        try:
            from applicationinsights import TelemetryClient

            tc = TelemetryClient(settings.applicationinsights_connection_string)
            logger.info("Application Insights telemetry enabled")
        except ImportError:
            logger.warning("applicationinsights package not installed — skipping AI telemetry")


@contextmanager
def trace_operation(module: str, operation: str, properties: dict[str, Any] | None = None):
    start = time.perf_counter()
    props = {"module": module, "operation": operation, **(properties or {})}
    try:
        yield props
        elapsed = (time.perf_counter() - start) * 1000
        logger.info("OK module=%s op=%s duration_ms=%.1f", module, operation, elapsed)
    except Exception as exc:
        elapsed = (time.perf_counter() - start) * 1000
        logger.error(
            "ERROR module=%s op=%s duration_ms=%.1f error=%s",
            module, operation, elapsed, str(exc),
        )
        raise
