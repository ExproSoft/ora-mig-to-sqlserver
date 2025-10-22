"""Error taxonomy for the conversion engine."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum, auto
from typing import Optional


class Severity(Enum):
    """Severity levels for diagnostics."""

    WARNING = auto()
    ERROR = auto()
    CRITICAL = auto()


@dataclass(slots=True)
class Diagnostic:
    """Represents a structured diagnostic message."""

    code: str
    message: str
    severity: Severity
    artifact: Optional[str] = None
    remediation: Optional[str] = None
    snippet: Optional[str] = None
    plugin: Optional[str] = None

    def to_dict(self) -> dict:
        return {
            "code": self.code,
            "message": self.message,
            "severity": self.severity.name,
            "artifact": self.artifact,
            "remediation": self.remediation,
            "snippet": self.snippet,
            "plugin": self.plugin,
        }


class ConversionError(RuntimeError):
    """Raised for blocking conversion failures."""

    def __init__(self, diagnostic: Diagnostic):
        super().__init__(diagnostic.message)
        self.diagnostic = diagnostic
