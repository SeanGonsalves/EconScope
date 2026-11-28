"""Execute existing EconScope notebooks in isolated top-to-bottom namespaces."""

import os
from pathlib import Path

import nbformat

ROOT = Path(__file__).resolve().parent
NOTEBOOK_DIR = ROOT / "notebooks"


def execute_notebook(path: Path) -> None:
    notebook = nbformat.read(path, as_version=4)
    namespace = {"__name__": "__main__", "__file__": str(path)}
    os.chdir(ROOT)
    for index, cell in enumerate(notebook.cells):
        if cell.cell_type == "code":
            exec(  # noqa: S102
                compile(cell.source, f"{path.name}:cell-{index}", "exec"),
                namespace,
            )
    print(f"Executed {path.name}")


if __name__ == "__main__":
    for path in sorted(NOTEBOOK_DIR.glob("[0-9][0-9]_*.ipynb")):
        execute_notebook(path)
