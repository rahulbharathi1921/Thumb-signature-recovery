from dataclasses import dataclass
from pathlib import Path


@dataclass(slots=True)
class RecoveredArtifact:
    source_path: Path
    output_path: Path
    media_type: str

