"""salary-data-license CLI."""

from __future__ import annotations

import json
from pathlib import Path

import click
import pandas as pd

from .rollup import SalaryRecord, aggregate


@click.group()
def cli() -> None:
    """Salary intelligence dataset packaging."""


@cli.command()
@click.argument("records_jsonl", type=click.Path(exists=True, path_type=Path))
@click.option("--out-csv", type=click.Path(path_type=Path), required=True)
@click.option("--out-parquet", type=click.Path(path_type=Path))
def rollup(records_jsonl: Path, out_csv: Path, out_parquet: Path | None) -> None:
    """Aggregate raw salary records into bands; emit CSV (and Parquet)."""
    records: list[SalaryRecord] = []
    with records_jsonl.open(encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            d = json.loads(line)
            records.append(SalaryRecord(**d))

    df = aggregate(records)
    if df.empty:
        click.echo("(no records)")
        return

    out_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_csv, index=False)
    click.echo(f"wrote {len(df)} rows to {out_csv}")
    if out_parquet:
        df.to_parquet(out_parquet, index=False, engine="pyarrow")
        click.echo(f"wrote {out_parquet}")


if __name__ == "__main__":
    cli()
