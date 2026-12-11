"""
{{PAPER_TITLE}} — Evaluation, Verification, and Diagnostics

Paper: {{PAPER_SOURCE}}
Implements: {{METRICS_OR_VERIFICATION_DESCRIPTION}}

Section references:
  {{§SECTION}} — {{evaluation or verification methodology}}

NOTE: This file provides metric, error-norm, and invariant computation functions
      only. It does NOT handle data loading or running the full simulation/model.
"""

from typing import Any, Dict, Optional

import numpy as np


def compute_{{METRIC_1}}(
    output: Any,
    reference: Optional[Any] = None,
) -> float:
    """§{{SECTION}} — Compute {{metric, error norm, or conservation check}}.

    "{{Quote from paper about evaluation metric or verification test}}"

    Examples by domain:
      - Simulation / PDE: relative L2 error ||u - u_ref||_2 / ||u_ref||_2,
        L_inf error, mass/energy conservation drift |E(t) - E(0)|.
      - ML / Surrogate: accuracy, BLEU, RMSE, R^2.

    Args:
        output: simulated state or model predictions — shape: ({{dims}})
        reference: analytical solution, high-res reference, or ground truth

    Returns:
        Scalar metric / error value as a float.
    """
    # §{{SECTION}} — computation
    pass  # REPLACE with actual metric or verification check


def compute_all_metrics(
    output: Any,
    reference: Optional[Any] = None,
) -> Dict[str, float]:
    """Compute all evaluation/verification metrics reported in the paper.

    §{{SECTION}} — "We report {{metric_1}}, {{metric_2}}, ..."
    """
    return {
        "{{metric_1}}": compute_{{METRIC_1}}(output, reference),
        # Add more metrics / invariant checks as needed
    }
