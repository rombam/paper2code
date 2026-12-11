"""
{{PAPER_TITLE}} — Inputs, Initial/Boundary Conditions, and Data Loading

Paper: {{PAPER_SOURCE}}
Implements: {{INPUT_OR_DATA_DESCRIPTION}}

Section references:
  {{§SECTION}} — {{description}}

Note:
  Adapt this module to the paper's domain:
  - For simulation / numerical papers: generate meshes/grids, initial conditions,
    boundary conditions, forcing functions, or parameter sets.
  - For data-driven / ML papers: provide a Dataset skeleton with clear TODOs
    and manual download instructions (never auto-download datasets).
"""

from pathlib import Path
from typing import Any, Dict, Tuple

import numpy as np


# ---------------------------------------------------------------------------
# Pattern A: Domain, Mesh, and Initial / Boundary Conditions (Simulation)
# ---------------------------------------------------------------------------

def build_domain(config: dict) -> Dict[str, np.ndarray]:
    """§{{SECTION}} — Construct computational domain / grid / graph.

    "{{Quote from paper describing domain discretization}}"
    """
    # §{{SECTION}} — grid / mesh construction
    raise NotImplementedError("Implement domain construction per §{{SECTION}}")


def build_initial_state(domain: Dict[str, np.ndarray], config: dict) -> Any:
    """§{{SECTION}} — Construct initial state / initial conditions.

    "{{Quote from paper describing initial conditions}}"
    """
    raise NotImplementedError("Implement initial condition per §{{SECTION}}")


def apply_boundary_conditions(state: Any, domain: Dict[str, np.ndarray], config: dict) -> Any:
    """§{{SECTION}} — Enforce boundary conditions.

    "{{Quote from paper describing boundary conditions}}"
    """
    raise NotImplementedError("Implement boundary conditions per §{{SECTION}}")


# ---------------------------------------------------------------------------
# Pattern B: External Dataset Skeleton (when paper uses benchmark datasets)
# ---------------------------------------------------------------------------

class {{DATASET_CLASS}}:
    """§{{SECTION}} — Dataset / input loader for {{PAPER_TITLE}}.

    "{{Quote from paper about the dataset or experimental inputs}}"

    Expected data format:
        {{describe the expected file structure / data format}}

    How to obtain:
        {{instructions for obtaining the data manually}}
    """

    def __init__(self, data_dir: str, split: str = "train"):
        self.data_dir = Path(data_dir)
        self.split = split
        # TODO: Load file list / metadata without auto-downloading

    def __len__(self) -> int:
        raise NotImplementedError("Implement __len__ for your data format")

    def __getitem__(self, idx: int) -> Dict[str, Any]:
        raise NotImplementedError("Implement __getitem__ for your data format")
