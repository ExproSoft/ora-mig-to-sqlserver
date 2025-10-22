"""Data type mapping infrastructure."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Dict, Iterable, List, Optional

from .errors import Diagnostic, Severity


@dataclass(slots=True)
class MappingRule:
    """Represents a single mapping rule."""

    oracle_type: str
    target: str
    condition: Optional[Callable[[Dict[str, int | str]], bool]] = None
    notes: Optional[str] = None
    severity_on_fallback: Severity = Severity.WARNING

    def applies(self, metadata: Dict[str, int | str]) -> bool:
        if not self.condition:
            return True
        return bool(self.condition(metadata))


class DataTypeMapper:
    """Maps Oracle data types to SQL Server targets."""

    def __init__(self, default_mappings: Iterable[MappingRule]):
        self._rules: Dict[str, List[MappingRule]] = {}
        for rule in default_mappings:
            self.register(rule)

    def register(self, rule: MappingRule) -> None:
        self._rules.setdefault(rule.oracle_type.upper(), []).append(rule)

    def resolve(self, oracle_type: str, **metadata: int | str) -> tuple[str, list[Diagnostic]]:
        diagnostics: list[Diagnostic] = []
        rules = self._rules.get(oracle_type.upper())
        if not rules:
            diagnostics.append(
                Diagnostic(
                    code="DATATYPE_UNMAPPED",
                    message=f"No mapping found for Oracle type {oracle_type}",
                    severity=Severity.ERROR,
                    remediation="Register a plugin or configuration override for this type.",
                )
            )
            return oracle_type, diagnostics

        for rule in reversed(rules):
            if rule.applies(metadata):
                if rule.notes:
                    diagnostics.append(
                        Diagnostic(
                            code="DATATYPE_MAPPING_NOTE",
                            message=rule.notes,
                            severity=Severity.WARNING,
                        )
                    )
                metadata_str = {k: metadata[k] for k in metadata}
                try:
                    target = rule.target.format(**metadata_str)
                except Exception:
                    target = rule.target
                return target, diagnostics

        diagnostics.append(
            Diagnostic(
                code="DATATYPE_FALLBACK",
                message=f"No specific mapping rule satisfied for {oracle_type}; using last registered target.",
                severity=Severity.WARNING,
            )
        )
        return rules[-1].target, diagnostics


DEFAULT_RULES = [
    MappingRule("NUMBER", "DECIMAL(38,10)", notes="Default precision applied."),
    MappingRule(
        "NUMBER",
        "DECIMAL({precision},{scale})",
        condition=lambda meta: "precision" in meta and "scale" in meta,
        notes="Precision/scale honored from metadata.",
    ),
    MappingRule("DATE", "DATETIME2", notes="Using DATETIME2 for broader range."),
    MappingRule("CLOB", "NVARCHAR(MAX)", notes="Large text stored as NVARCHAR(MAX)."),
    MappingRule("BLOB", "VARBINARY(MAX)", notes="Binary data stored as VARBINARY(MAX)."),
]


def create_default_mapper() -> DataTypeMapper:
    return DataTypeMapper(DEFAULT_RULES)
