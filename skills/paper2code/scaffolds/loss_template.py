"""
{{PAPER_TITLE}} — Objective, Residual, Energy, or Loss Functions

Paper: {{PAPER_SOURCE}}
Implements: {{OBJECTIVE_OR_LOSS_DESCRIPTION}}

Section references:
  {{§SECTION}}, Eq. {{N}} — {{DESCRIPTION}}

Note:
  Use this module for loss functions, PDE/solver residuals, variational energy
  functionals, or optimization objectives. Omit this file if the paper does not
  define one.
"""

from typing import Any, Optional

import numpy as np


def compute_{{OBJECTIVE_NAME}}(
    state_or_pred: Any,
    reference_or_target: Optional[Any] = None,
    **kwargs: Any,
) -> float:
    """§{{SECTION}}, Eq. {{N}} — {{Objective / residual / loss name from paper}}.

    "{{Exact quote from paper describing this quantity}}"

    Mathematical formulation:
        {{F = formula as written in paper}}

    Args:
        state_or_pred: system state or model output — shape: ({{dims}})
        reference_or_target: optional reference/target — shape: ({{dims}})

    Returns:
        Scalar objective, residual norm, energy, or loss value.
    """
    # §{{SECTION}}, Eq. {{N}} — step-by-step following the equation
    # Each intermediate computation gets a shape comment

    # NOTE on numerical stability / discretization:
    # {{describe any stability, quadrature, or boundary considerations}}

    pass  # REPLACE with actual computation
