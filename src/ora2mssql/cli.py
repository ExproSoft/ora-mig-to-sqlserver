"""Command-line interface for the conversion engine."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from typing import Iterable, List, Tuple

from .artifacts import Artifact
from .config import ConfigLoader
from .converter import ConversionEngine
from .logging import JsonLogger


def parse_args(argv: List[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Oracle to SQL Server converter")

    parser.add_argument(
        "inputs",
        nargs="+",
        help="Input Oracle SQL files or directories containing .sql files",
    )
    parser.add_argument("--config", action="append", default=[], help="Configuration JSON files")
    parser.add_argument("--output", type=Path, required=True, help="Output directory for converted SQL")
    parser.add_argument("--schema-prefix", type=str, help="Schema prefix to add to SQL objects")
    return parser.parse_args(argv)


def _discover_inputs(paths: Iterable[Path]) -> List[Tuple[Path, Path]]:
    discovered: List[Tuple[Path, Path]] = []
    for path in paths:
        if path.is_dir():
            for sql_file in sorted(path.rglob("*.sql")):
                if sql_file.is_file():
                    discovered.append((sql_file, path))
        elif path.is_file():
            discovered.append((path, path.parent))
        else:
            raise FileNotFoundError(f"Input path not found: {path}")
    return discovered


def _artifact_name(file_path: Path, base_path: Path) -> str:
    try:
        relative = file_path.relative_to(base_path)
    except ValueError:
        relative = file_path.name
    else:
        relative = relative
    relative_path = Path(relative)
    no_suffix = relative_path.with_suffix("")
    return "_".join(no_suffix.parts)


def collect_artifacts(paths: Iterable[Path]) -> List[Artifact]:
    discovered = _discover_inputs(paths)
    artifacts: List[Artifact] = []
    for file_path, base_path in discovered:
        name = _artifact_name(file_path, base_path)
        artifacts.append(
            Artifact(name=name, oracle_sql=file_path.read_text(encoding="utf-8"))
        )
    return artifacts


def run(argv: List[str] | None = None) -> int:
    args = parse_args(argv)
    
    # Load configuration
    config_loader = ConfigLoader.from_files(*[Path(path) for path in args.config])
    config = config_loader.merge()
    
    # Override schema prefix from command line if provided
    if args.schema_prefix:
        config.schema_prefix = args.schema_prefix
    
    logger = JsonLogger()
    engine = ConversionEngine(config=config, logger=logger)
    input_paths = [Path(input_path) for input_path in args.inputs]
    artifacts = collect_artifacts(input_paths)
    result = engine.convert(artifacts)
    
    # The schema prefix is now applied in the converter, so we don't need to do it here
    
    args.output.mkdir(parents=True, exist_ok=True)
    for name, sql in result.artifacts.items():
        (args.output / f"{name}.sql").write_text(sql, encoding="utf-8")
    (args.output / "scorecard.json").write_text(result.scorecard.to_json(), encoding="utf-8")
    logger.info("conversion_complete", artifacts=len(result.artifacts), confidence=result.scorecard.confidence)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(run())