"""
{{PAPER_TITLE}} — Core Model / System Implementation

Paper: {{PAPER_SOURCE}}
Authors: {{AUTHORS}}
Year: {{YEAR}}

Implements: {{ONE_LINE_DESCRIPTION}}

Section references:
  {{§SECTION_1}} — {{DESCRIPTION_1}}
  {{§SECTION_2}} — {{DESCRIPTION_2}}
  {{§SECTION_3}} — {{DESCRIPTION_3}}

Note:
  Adapt the base class and array/tensor library (e.g., NumPy/SciPy for
  simulations and numerical solvers; PyTorch/JAX for neural models) to match
  the paper's domain.

Usage:
    from src.model import {{MAIN_CLASS}}, {{CONFIG_CLASS}}

    config = {{CONFIG_CLASS}}()
    system = {{MAIN_CLASS}}(config)
    output = system.step(state)  # or system(input_array)
"""

from dataclasses import dataclass
from typing import Any, Optional, Tuple

import numpy as np


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

@dataclass
class {{CONFIG_CLASS}}:
    """All system / model parameters.

    Values from {{PAPER_TITLE}} unless marked [UNSPECIFIED].
    Matches configs/base.yaml — change values there, not here.
    """
    # §{{SECTION}} — "quote from paper"
    # {{PARAM_1_NAME}}: {{TYPE}} = {{VALUE}}
    # [UNSPECIFIED] — our choice; alternatives: ...
    # {{PARAM_2_NAME}}: {{TYPE}} = {{VALUE}}

    pass  # REPLACE with actual config fields


# ---------------------------------------------------------------------------
# Core Components / Operators
# ---------------------------------------------------------------------------

class {{COMPONENT_A}}:
    """§{{SECTION}} — {{Description of component, operator, or layer from paper}}.

    "{{Exact quote from paper describing this component}}"
    """

    def __init__(self, config: {{CONFIG_CLASS}}):
        self.config = config
        # §{{SECTION}} — initialize operators, coefficients, or sub-modules
        pass  # REPLACE

    def __call__(self, state: Any) -> Any:
        """Apply {{COMPONENT_A}}.

        Args:
            state: {{description}} — shape: ({{dims}}), units: {{units_if_applicable}}

        Returns:
            {{description}} — shape: ({{dims}})
        """
        # §{{SECTION}} — implementation mirroring paper equations
        # Every non-trivial array/tensor operation gets a shape comment:
        # flux = ...  # (nx, ny) -> (nx, ny)
        pass  # REPLACE


class {{COMPONENT_B}}:
    """§{{SECTION}} — {{Description of component from paper}}."""

    def __init__(self, config: {{CONFIG_CLASS}}):
        self.config = config
        pass  # REPLACE

    def __call__(self, state: Any) -> Any:
        pass  # REPLACE


# ---------------------------------------------------------------------------
# Main System / Model
# ---------------------------------------------------------------------------

class {{MAIN_CLASS}}:
    """§{{SECTION}} — {{Paper's name for the system, solver, or model}}.

    Composed of:
      - {{COMPONENT_A}} (§{{SECTION_A}})
      - {{COMPONENT_B}} (§{{SECTION_B}})

    "{{Quote from paper describing the overall formulation}}"
    """

    def __init__(self, config: {{CONFIG_CLASS}}):
        self.config = config
        # REPLACE with actual component instantiation

    def step(self, state: Any, **kwargs: Any) -> Any:
        """Advance one step or compute one forward evaluation per §{{SECTION}}.

        (Rename to `forward` if implementing a PyTorch/JAX neural module.)

        Args:
            state: {{description}} — shape: ({{input_dims}})

        Returns:
            {{description}} — shape: ({{output_dims}})
        """
        # §{{SECTION}} — step-by-step following the paper's presentation order
        # Shape comments on every array/tensor operation
        pass  # REPLACE
