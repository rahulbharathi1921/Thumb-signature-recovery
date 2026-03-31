from pathlib import Path

import typer

from thumb_signature_recovery.application.use_cases import should_scan
from thumb_signature_recovery.infrastructure.recovery import recover_from_file

app = typer.Typer(help="Recover images embedded inside binary thumbnail cache files.")


@app.command()
def recover(
    input_dir: Path = typer.Argument(..., exists=True, file_okay=False, help="Folder containing cache files."),
    output_dir: Path = typer.Argument(..., help="Folder for recovered artifacts."),
    extensions: str = typer.Option(".thumb,.cache", "--extensions", help="Comma-separated filename suffix filters."),
) -> None:
    suffixes = {value.strip().lower() for value in extensions.split(",") if value.strip()}
    recovered_count = 0
    for path in sorted(input_dir.rglob("*")):
        if not should_scan(path, suffixes):
            continue
        artifacts = recover_from_file(path, output_dir)
        recovered_count += len(artifacts)
        typer.echo(f"{path.name}: recovered {len(artifacts)} artifacts")
    typer.echo(f"Total recovered files: {recovered_count}")


def main() -> None:
    app()


if __name__ == "__main__":
    main()

