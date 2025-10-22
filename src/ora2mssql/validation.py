"""Validation and scorecard generation."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Dict, Iterable, List

from .errors import Diagnostic, Severity


Validator = Callable[["ValidationContext"], Iterable[Diagnostic]]


@dataclass(slots=True)
class ValidationContext:
    artifacts: Dict[str, str]
    diagnostics: List[Diagnostic] = field(default_factory=list)


class ValidationPipeline:
    def __init__(self):
        self._validators: List[Validator] = []

    def register(self, validator: Validator) -> None:
        self._validators.append(validator)

    def run(self, context: ValidationContext) -> List[Diagnostic]:
        all_diagnostics: List[Diagnostic] = []
        for validator in self._validators:
            for diagnostic in validator(context):
                all_diagnostics.append(diagnostic)
        context.diagnostics.extend(all_diagnostics)
        return all_diagnostics


def syntax_validator(context: ValidationContext) -> Iterable[Diagnostic]:
    for name, body in context.artifacts.items():
        if "CREATE" not in body.upper():
            yield Diagnostic(
                code="VALIDATION_MISSING_CREATE",
                message=f"Artifact {name} lacks CREATE statement.",
                severity=Severity.ERROR,
            )


def confidence_score(context: ValidationContext) -> float:
    penalties = sum(1 for diag in context.diagnostics if diag.severity != Severity.WARNING)
    base = max(len(context.artifacts), 1)
    score = max(0.0, 1.0 - penalties / base)
    return score
