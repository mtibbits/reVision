"""Error and warning types shared by every build stage."""

from pathlib import Path


class BuildError(Exception):
    """A content or configuration problem that must stop the build.

    The message always names the file and, where possible, the key path or line.
    """


def read_utf8(path: Path, where: str | Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError as e:
        raise BuildError(f"{where}: not valid UTF-8 ({e})") from e


class Report:
    """Collects non-fatal warnings during a build for a summary at the end."""

    def __init__(self) -> None:
        self.warnings: list[str] = []

    def warn(self, message: str) -> None:
        self.warnings.append(message)
