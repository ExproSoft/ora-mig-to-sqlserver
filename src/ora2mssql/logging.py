"""Structured logging helpers."""

from __future__ import annotations

import json
import sys
import time
from dataclasses import asdict, dataclass, field
from typing import Any, Dict, Iterable, Optional

from .errors import Diagnostic


@dataclass(slots=True)
class LogRecord:
    level: str
    message: str
    timestamp: float = field(default_factory=lambda: time.time())
    context: Dict[str, Any] = field(default_factory=dict)
    diagnostic: Optional[Diagnostic] = None

    def to_dict(self) -> Dict[str, Any]:
        payload: Dict[str, Any] = {
            "ts": self.timestamp,
            "level": self.level,
            "message": self.message,
        }
        if self.context:
            payload["context"] = self.context
        if self.diagnostic:
            payload["diagnostic"] = self.diagnostic.to_dict()
        return payload


class JsonLogger:
    """Minimal structured JSON logger."""

    def __init__(self, stream=None):
        self.stream = stream or sys.stdout

    def log(self, level: str, message: str, **context: Any) -> None:
        record = LogRecord(level=level.upper(), message=message, context=context)
        self.stream.write(json.dumps(record.to_dict()) + "\n")

    def info(self, message: str, **context: Any) -> None:
        self.log("info", message, **context)

    def warning(self, message: str, **context: Any) -> None:
        self.log("warn", message, **context)

    def error(self, message: str, diagnostic: Optional[Diagnostic] = None, **context: Any) -> None:
        record = LogRecord(level="ERROR", message=message, context=context, diagnostic=diagnostic)
        self.stream.write(json.dumps(record.to_dict()) + "\n")

    def flush(self) -> None:
        if hasattr(self.stream, "flush"):
            self.stream.flush()


def merge_contexts(*contexts: Iterable[Optional[Dict[str, Any]]]) -> Dict[str, Any]:
    merged: Dict[str, Any] = {}
    for context in contexts:
        if not context:
            continue
        merged.update(context)
    return merged
