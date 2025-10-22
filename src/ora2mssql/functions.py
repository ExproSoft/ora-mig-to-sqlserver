"""Function translation catalogue."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict, Iterable, List, Tuple

from .errors import Diagnostic, Severity


@dataclass(slots=True)
class Translation:
    oracle_name: str
    translator: Callable[[Tuple[str, ...]], str]
    notes: str = ""


class FunctionCatalog:
    def __init__(self, translations: Iterable[Translation]):
        self._translations: Dict[str, List[Translation]] = {}
        for translation in translations:
            self.register(translation)

    def register(self, translation: Translation) -> None:
        self._translations.setdefault(translation.oracle_name.upper(), []).append(translation)

    def translate(self, oracle_name: str, *args: str) -> tuple[str, list[Diagnostic]]:
        diagnostics: list[Diagnostic] = []
        candidates = self._translations.get(oracle_name.upper())
        if not candidates:
            diagnostics.append(
                Diagnostic(
                    code="FUNCTION_UNSUPPORTED",
                    message=f"Function {oracle_name} requires manual conversion.",
                    severity=Severity.ERROR,
                    remediation="Install plugin or create helper UDF.",
                )
            )
            return oracle_name, diagnostics
        translation = candidates[0]
        result = translation.translator(args)
        if translation.notes:
            diagnostics.append(
                Diagnostic(
                    code="FUNCTION_TRANSLATION_NOTE",
                    message=translation.notes,
                    severity=Severity.WARNING,
                )
            )
        return result, diagnostics


DEFAULT_TRANSLATIONS = [
    Translation("NVL", lambda args: f"COALESCE({', '.join(args)})", notes="Mapped to COALESCE."),
    Translation("DECODE", lambda args: _decode_to_case(args), notes="Translated to CASE expression."),
    Translation("SYSDATE", lambda args: "GETDATE()", notes="Timezone differences may apply."),
]


def _decode_to_case(args: Tuple[str, ...]) -> str:
    if len(args) < 3:
        raise ValueError("DECODE requires at least three arguments")
    expression = args[0]
    pairs = args[1:-1]
    default = args[-1]
    clauses = []
    for i in range(0, len(pairs), 2):
        if i + 1 >= len(pairs):
            break
        when = pairs[i]
        then = pairs[i + 1]
        clauses.append(f"WHEN {expression} = {when} THEN {then}")
    return "CASE " + " ".join(clauses) + f" ELSE {default} END"


def create_default_catalog() -> FunctionCatalog:
    return FunctionCatalog(DEFAULT_TRANSLATIONS)
