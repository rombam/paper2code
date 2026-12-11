# Stage 4: Code Generation

## Purpose
Generate the implementation repository. Every line of code must be anchored to the paper. Every unspecified choice must be flagged. The output should look like it was written by someone who read the paper three times and implemented it carefully.

## Input
- Contribution analysis from Stage 2
- Ambiguity audit from Stage 3
- Paper sections from Stage 1
- Official code repository (if found — URL in `paper_metadata.json` under `official_code`)

## Output
- `{paper_slug}/` directory with all generated files

---

## Pre-generation checklist

Before writing any code, verify:
- [ ] You have the contribution statement (what exactly are you implementing?)
- [ ] You have the ambiguity audit (what is specified vs. unspecified?)
- [ ] You know the paper type (architecture / training method / inference technique / etc.)
- [ ] You've read `guardrails/scope_enforcement.md` to know what's in/out of scope
- [ ] You've read the relevant `knowledge/` files for domain-specific gotchas
- [ ] You've checked `knowledge/paper_to_code_mistakes.md` for relevant pitfalls
- [ ] You've checked if official code exists (in `paper_metadata.json`) and reviewed any `[FROM_OFFICIAL_CODE]` items in the ambiguity audit

---

## File generation order

Generate files in this order (dependencies flow downward; adapt file names and omit modules that don't apply to the paper's domain):

1. `configs/base.yaml` — all parameters first, so code can reference them (`scaffolds/config_template.yaml`)
2. `src/utils.py` — shared utilities (math helpers, grid operators, masking, etc.)
3. `src/model.py` — core system, solver, or model architecture (`scaffolds/model_template.py`)
4. `src/loss.py` — objective, residual, energy functional, or loss functions, if applicable (`scaffolds/loss_template.py`)
5. `src/data.py` — domain/IC/BC builders or dataset skeleton (`scaffolds/data_template.py`)
6. `src/simulate.py` or `src/train.py` — simulation/solver driver (`scaffolds/simulate_template.py`) or training loop (`scaffolds/train_template.py`), if in scope
7. `src/evaluate.py` — evaluation metrics, error norms, or conservation checks (`scaffolds/evaluate_template.py`)
8. `requirements.txt` — dependencies
9. `REPRODUCTION_NOTES.md` — from the ambiguity audit (`scaffolds/reproduction_notes_template.md`)
10. `README.md` — project readme (`scaffolds/readme_template.md`)

---

## Citation anchoring — mandatory for all code

Every class definition, every non-trivial function, every implementation choice must have a citation comment. Use this format consistently:

```python
# §3.2 — "We apply layer normalization before each sub-layer"
# This is the Pre-LN variant (Ba et al., 2016)

# §3.2, Eq. 2 — attention_weights = softmax(QK^T / sqrt(d_k))

# §4.1, Table 2 — d_model = 512, h = 8, d_ff = 2048

# [UNSPECIFIED] Paper does not state epsilon for LayerNorm — using 1e-6
# Alternatives: 1e-5 (PyTorch default), 1e-8 (some older implementations)

# [PARTIALLY_SPECIFIED] "We use dropout for regularization" (§3.3)
# Rate of 0.1 stated in §4.1, but placement not specified — applying after attention and FFN

# [ASSUMPTION] Using pre-norm based on "we found pre-norm more stable" (§4.1)
# Figure 1 shows post-norm, creating ambiguity. We follow the text.

# [FROM_OFFICIAL_CODE] Using learned positional embeddings
# github.com/author/repo/blob/main/model.py#L42
```

The `§` symbol is non-negotiable. Use it consistently for section references.

---

## Shape and unit comments — mandatory for array/tensor operations

Every non-trivial array or tensor operation must have a comment showing the shape transformation (and physical units when applicable):

```python
x = self.embedding(input_ids)  # (batch, seq_len) -> (batch, seq_len, d_model)
q = self.W_q(x)  # (batch, seq_len, d_model) -> (batch, seq_len, d_model)
q = q.view(batch, seq_len, self.n_heads, self.d_k).transpose(1, 2)  # (batch, n_heads, seq_len, d_k)
scores = torch.matmul(q, k.transpose(-2, -1)) / math.sqrt(self.d_k)  # (batch, n_heads, seq_len, seq_len)
```

---

## configs/base.yaml

Every hyperparameter in one place. No magic numbers in code. Format:

```yaml
# Configuration for {paper_title}
# Paper: {paper_source}
# All values cited to paper section or flagged as [UNSPECIFIED]

model:
  d_model: 512          # §3.1 — "d_model = 512"
  n_heads: 8            # §3.1 — "h = 8"
  n_layers: 6           # §3.1 — "N = 6"
  d_ff: 2048            # §3.1 — "d_ff = 2048"
  dropout: 0.1          # §4.1 — "P_drop = 0.1"
  activation: "relu"    # [UNSPECIFIED] — Paper does not specify activation in FFN
  norm_eps: 1.0e-6      # [UNSPECIFIED] — LayerNorm epsilon not stated

training:
  optimizer: "adam"      # §4.1 — "We use the Adam optimizer"
  lr: 0.0001            # §4.1 — from the LR schedule formula
  betas: [0.9, 0.98]    # §4.1 — "β1 = 0.9, β2 = 0.98"
  eps: 1.0e-9           # §4.1 — "ε = 10^-9"
  warmup_steps: 4000    # §4.1 — "warmup_steps = 4000"
  # ... etc
```

---

## src/model.py (System / Model)

Adapt the framework to the paper: use plain Python/NumPy/SciPy for numerical or simulation papers unless the paper is a neural/differentiable model (PyTorch/JAX). Structure:

```python
"""
{Paper title} — Core System / Model

Paper: {paper_source}
Implements: {one-line description of what this file implements}

Section references:
  §X.Y — {what it describes}
  §X.Z — {what it describes}
"""

from dataclasses import dataclass
from typing import Any, Optional, Tuple
# Import numpy/scipy for numerical/simulation papers, or torch/jax for ML models


@dataclass
class ModelConfig:
    """Configuration for {model name}.
    
    All defaults from {paper reference} unless marked [UNSPECIFIED].
    """
    # §X.Y — "description from paper"
    param_name: type = default_value


class ComponentA(nn.Module):
    """§X.Y — Implements {component description from paper}.
    
    "{Exact quote from paper describing this component}"
    """
    # ...


class ComponentB(nn.Module):
    """§X.Z — Implements {component description from paper}."""
    # ...


class MainModel(nn.Module):
    """§X — {Paper's name for the model}.
    
    Composed of:
      - ComponentA (§X.Y)
      - ComponentB (§X.Z)
    """
    
    def __init__(self, config: ModelConfig):
        super().__init__()
        # Build components
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """
        Forward pass following §X.Y description.
        
        Args:
            x: {description} — shape: (batch, ...)
            
        Returns:
            {description} — shape: (batch, ...)
        """
        # Implementation with shape comments on every operation
```

### Rules for model.py

1. **Match paper notation in variable names.** If the paper uses Q, K, V — use `q`, `k`, `v`. If it uses `h` for heads — use `n_heads` (slightly more readable but add comment `# h in paper notation`).

2. **One class per conceptual component.** If the paper describes attention, feed-forward, and the overall block as separate concepts — make them separate classes. Do not put everything in one monolithic class.

3. **Config dataclass, not scattered parameters.** All hyperparameters come from a config dataclass. No `512` literals anywhere.

4. **Forward method mirrors paper flow.** The operations in `forward()` should follow the same order as the paper describes them. A reader should be able to follow along in the paper.

5. **No dead code.** Don't add methods "for convenience" that aren't needed. No `save/load`, no `from_pretrained`, no `num_parameters` — unless the paper contribution involves them.

---

## src/loss.py (Objective / Residual / Loss — if applicable)

### Rules

1. **Implement the exact equation from the paper.** Reference the equation number.
2. **Note numerical stability considerations.** Log-sum-exp, division-by-zero guards, quadrature/discretization precision, etc.
3. **If the paper uses a standard loss or norm with modifications, implement only the modifications and wrap the standard one.**
4. **Comment where the paper's definition differs from library built-ins.** This is a common source of bugs.
5. **Omit if not applicable** (e.g., pure forward simulations with no loss, energy functional, or residual).

---

## src/data.py (Inputs / Initial & Boundary Conditions / Dataset)

### Rules

1. **For simulation/numerical papers**: provide clean builders for grids/meshes, initial conditions, boundary conditions, and forcing/parameters from config.
2. **For dataset-based papers**: provide a Dataset skeleton (not a complete pipeline) showing expected format, preprocessing, and returned shapes/types, with clear TODOs.
3. **Do not hardcode paths.** Use config or arguments.
4. **Do not download datasets automatically.** Add instructions in docstring.

---

## src/simulate.py or src/train.py

### Include only if simulation or training is in scope (see contribution analysis)

1. **For simulation/numerical papers (Type g)**: use `scaffolds/simulate_template.py` as `src/simulate.py`. Implement the exact time-stepping, iterative solver, or Monte Carlo loop from the paper's algorithm, including stability checks (e.g., CFL) and stopping criteria.
2. **If the contribution IS the training method** (Type b paper): use `scaffolds/train_template.py` as `src/train.py`. The training loop must precisely follow the paper's algorithm.
3. **If the contribution is architectural** (Type a paper): provide a minimal training example that instantiates the model and runs one forward/backward pass. Not a full training pipeline.
4. **Always source parameters from `configs/base.yaml`** (optimizer/LR schedule for training, or `dt`/tolerances/stopping criteria for simulation).

---

## src/evaluate.py

1. **Implement the exact metrics, error norms, or conservation/invariant checks reported in the paper.**
2. **Note which package/definition is used** (e.g., relative vs. absolute L₂ norm, sacrebleu vs. nltk BLEU).
3. **Keep it focused on metric/verification functions** (takes outputs and optional analytical/reference values, returns numbers).

---

## src/utils.py

1. **Only include utilities that are shared across multiple files** (e.g., differential operators, masking functions, positional encoding).
2. **Do not create a "utils" dumping ground.** If a utility is only used in one file, put it in that file.

---

## requirements.txt

```
numpy>=1.24.0
pyyaml>=6.0
# Add domain-specific dependencies below (e.g., scipy>=1.11.0 or torch>=2.0.0)
```

Pin major versions only. Add comments for why each dependency is needed.

---

## REPRODUCTION_NOTES.md

Transform the ambiguity audit from Stage 3 into a researcher-facing document. Use the template from `scaffolds/reproduction_notes_template.md`. This is a first-class deliverable — not an afterthought. See the scaffold template for the exact structure.

---

## README.md (for the generated project)

Use the template from `scaffolds/readme_template.md`. Should include:
- Paper title, authors, link
- What this implementation covers (from contribution statement)
- Quick-start: how to run the model
- File structure with one-line descriptions
- Citation

---

## Code quality final check

Before declaring this stage complete:

- [ ] No magic numbers — every literal is from the config
- [ ] No missing citations — every class and non-trivial function has a `§` reference
- [ ] No missing shape comments — every tensor operation has a shape annotation
- [ ] No silent assumptions — every UNSPECIFIED item has a `[UNSPECIFIED]` comment
- [ ] No dead code — everything that exists is used
- [ ] No relative imports — all imports are absolute
- [ ] Type hints on all function signatures
- [ ] The model's forward pass mirrors the paper's description order
- [ ] The config file has a citation comment on every parameter
- [ ] `REPRODUCTION_NOTES.md` is complete and covers every ambiguity from Stage 3

---

## What NOT to generate

Read this list before writing any code. If you find yourself about to write any of these, stop:

- Do NOT reimplement standard components the paper references but doesn't describe. Import or note the dependency.
- Do NOT implement distributed training, checkpointing, experiment tracking, or logging infrastructure (unless it IS the paper's contribution).
- Do NOT implement baseline methods or comparison approaches.
- Do NOT download or embed datasets.
- Do NOT write unit tests (this is a reproduction scaffold, not a production library).
- Do NOT add CLI argument parsing beyond loading a config file.
- Do NOT add visualization code unless visualization IS the contribution.
- Do NOT add `if __name__ == "__main__"` blocks with complex logic — keep scripts minimal.
