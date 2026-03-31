from pathlib import Path


def should_scan(path: Path, extensions: set[str]) -> bool:
    return path.is_file() and any(path.name.lower().endswith(ext) for ext in extensions)


def build_output_name(base_name: str, media_type: str, index: int, extension: str) -> str:
    return f"{base_name}_{media_type}_{index}.{extension}"

