# A quiet breakup letter from the windowsill, photosynthesis optional.
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ResignedFern:
    farewell: str = (
        "Tell the watering chart I loved the effort, but the windowsill "
        "and I have agreed to see other seasons."
    )

    def leave_note(self) -> None:
        primary = Path("/output/entry.txt")
        for candidate in (primary, Path.cwd() / "entry.txt"):
            try:
                candidate.parent.mkdir(parents=True, exist_ok=True)
                candidate.write_text(self.farewell + "\n", encoding="utf-8")
                return
            except OSError:
                continue


if __name__ == "__main__":
    fern = ResignedFern()
    assert 1 <= len(fern.farewell) <= 160, "farewell note out of range"
    fern.leave_note()
