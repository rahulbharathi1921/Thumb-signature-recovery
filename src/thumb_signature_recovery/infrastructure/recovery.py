from pathlib import Path

from thumb_signature_recovery.domain.models import RecoveredArtifact


def recover_from_file(source_path: Path, output_dir: Path) -> list[RecoveredArtifact]:
    data = source_path.read_bytes()
    recovered: list[RecoveredArtifact] = []
    output_dir.mkdir(parents=True, exist_ok=True)
    base_name = source_path.stem

    recovered.extend(_recover_jpeg(data, base_name, source_path, output_dir, len(recovered)))
    recovered.extend(_recover_webp(data, base_name, source_path, output_dir, len(recovered)))
    recovered.extend(_recover_png(data, base_name, source_path, output_dir, len(recovered)))
    return recovered


def _recover_jpeg(data: bytes, base_name: str, source_path: Path, output_dir: Path, start_index: int) -> list[RecoveredArtifact]:
    artifacts: list[RecoveredArtifact] = []
    cursor = 0
    index = start_index
    while True:
        start = data.find(b"\xff\xd8\xff", cursor)
        if start == -1:
            break
        end = data.find(b"\xff\xd9", start)
        if end == -1:
            break
        payload = data[start : end + 2]
        output_path = output_dir / f"{base_name}_jpeg_{index}.jpg"
        output_path.write_bytes(payload)
        artifacts.append(RecoveredArtifact(source_path, output_path, "jpeg"))
        index += 1
        cursor = end + 2
    return artifacts


def _recover_webp(data: bytes, base_name: str, source_path: Path, output_dir: Path, start_index: int) -> list[RecoveredArtifact]:
    artifacts: list[RecoveredArtifact] = []
    cursor = 0
    index = start_index
    while True:
        start = data.find(b"RIFF", cursor)
        if start == -1 or start + 12 > len(data):
            break
        if data[start + 8 : start + 12] != b"WEBP":
            cursor = start + 1
            continue
        size = int.from_bytes(data[start + 4 : start + 8], "little")
        end = start + 8 + size
        if end > len(data):
            break
        payload = data[start:end]
        output_path = output_dir / f"{base_name}_webp_{index}.webp"
        output_path.write_bytes(payload)
        artifacts.append(RecoveredArtifact(source_path, output_path, "webp"))
        index += 1
        cursor = end
    return artifacts


def _recover_png(data: bytes, base_name: str, source_path: Path, output_dir: Path, start_index: int) -> list[RecoveredArtifact]:
    artifacts: list[RecoveredArtifact] = []
    cursor = 0
    index = start_index
    signature = b"\x89PNG\r\n\x1a\n"
    trailer = b"IEND\xaeB`\x82"
    while True:
        start = data.find(signature, cursor)
        if start == -1:
            break
        end = data.find(trailer, start)
        if end == -1:
            break
        payload = data[start : end + len(trailer)]
        output_path = output_dir / f"{base_name}_png_{index}.png"
        output_path.write_bytes(payload)
        artifacts.append(RecoveredArtifact(source_path, output_path, "png"))
        index += 1
        cursor = end + len(trailer)
    return artifacts

