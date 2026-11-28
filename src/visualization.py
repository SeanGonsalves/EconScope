from pathlib import Path

import seaborn as sns

sns.set_theme(style="whitegrid")


def save_figure(fig, path: Path, dpi: int = 180) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.tight_layout()
    fig.savefig(path, dpi=dpi, bbox_inches="tight")
