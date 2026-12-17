"""Entry point that records a single inherited dependency confession."""

from pathlib import Path


class DependencyHeir:
    """Hold the exact confession and know where it belongs."""

    confession = (
        "Just one more: my last dependency got archived in 2019 and named "
        "this package as its heir, and I don't argue with the dead."
    )
    destination = Path("/output/entry.txt")

    def render(self) -> str:
        return self.confession + "\n"


    def publish(self) -> None:
        self.destination.parent.mkdir(parents=True, exist_ok=True)
        self.destination.write_text(self.render(), encoding="utf-8")


def main() -> None:
    heir = DependencyHeir()
    heir.publish()


if __name__ == "__main__":
    main()
