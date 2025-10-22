"""Scorecard generation."""

from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from typing import Dict, List

from .errors import Diagnostic


@dataclass(slots=True)
class Scorecard:
    environment: str
    confidence: float
    diagnostics: List[Diagnostic]

    def to_json(self) -> str:
        payload = {
            "environment": self.environment,
            "confidence": self.confidence,
            "diagnostics": [diag.to_dict() for diag in self.diagnostics],
        }
        return json.dumps(payload, indent=2)
