# Stage 5: Walkthrough Notebook

## Purpose
Generate a Jupyter notebook that connects paper sections to code, making the implementation pedagogically useful. This is not for training — it's for understanding. A researcher should be able to read this notebook and understand exactly how every paper section maps to code.

## Input
- All generated code from Stage 4
- Paper sections from Stage 1
- Contribution analysis from Stage 2

## Output
- `{paper_slug}/notebooks/walkthrough.ipynb`

---

## Notebook structure

The notebook follows a strict section pattern. For each major component of the implementation:

### Cell pattern (repeat for each component)

#### Cell 1: Paper excerpt (Markdown)
A quoted block of the relevant paper passage that describes this component. Include the section number and, if applicable, the equation.

```markdown
## Multi-Head Attention (§3.2)

> "An attention function can be described as mapping a query and a set of key-value
> pairs to an output, where the query, keys, values, and output are all vectors.
> The output is computed as a weighted sum of the values, where the weight assigned
> to each value is computed by a compatibility function of the query with the
> corresponding key."
>
> — §3.2, Attention Is All You Need

**Equation 1:**
$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$
```

#### Cell 2: Code (Python)
The corresponding code from `src/model.py` or wherever this component is defined. Don't just import — inline the relevant class/function so the reader can see it without switching files.

```python
# From src/model.py — Multi-Head Attention

class MultiHeadAttention(nn.Module):
    """§3.2 — Multi-Head Attention mechanism."""
    # ... full implementation
```

#### Cell 3: Sanity check (Python)
A runnable check that verifies the component works correctly with toy dimensions:

```python
# Sanity check: verify output shapes match paper specification
config = ModelConfig(d_model=64, n_heads=4)  # Toy dimensions for CPU
attn = MultiHeadAttention(config)

batch, seq_len = 2, 10
x = torch.randn(batch, seq_len, config.d_model)

output = attn(x)
assert output.shape == (batch, seq_len, config.d_model), \
    f"Expected (2, 10, 64), got {output.shape}"
print(f"✓ MultiHeadAttention: input {x.shape} → output {output.shape}")
```

---

## Required sections

### 1. Setup and imports
```python
import numpy as np
# Import domain library (e.g. scipy, torch) as needed

# Use tiny dimensions / coarse grid / short horizon so everything runs on CPU in seconds
# Example (ML): BATCH_SIZE = 2, SEQ_LEN = 16, D_MODEL = 64
# Example (Simulation): NX = 32, NY = 32, N_STEPS = 10
```

Explain why dimensions are small: "We use reduced dimensions/resolution so the notebook runs instantly on CPU. The formulation/architecture is identical — only the scale changes."

### 2. Configuration
Show the config dataclass with paper citations on each field. Instantiate with toy/coarse dimensions.

### 3. One section per component or operator
Follow the paper's presentation order. If the paper describes components A, B, C (e.g., differential operators, force terms, or model layers), the notebook should have sections for A, B, C in that order, then the composed system.

For each: paper excerpt → code → sanity check.

### 4. Full system / model execution
Show how the components compose into the full system or model. Run a full forward pass or short simulation with synthetic/toy initial state. Verify output shape, finiteness, and basic bounds.

```python
# Full system / model check
system = TheSystem(config)
output = system.step(initial_state)  # or model(x)
print(f"✓ Full run: input {initial_state.shape} → output {output.shape}")
```

### 5. Objective / residual / loss function (if in scope)
Paper excerpt for the objective, residual, or loss → code → compute on toy inputs/states.

### 6. Verification step (training step OR simulation invariants)
- **For training papers**: run one forward + backward pass and verify gradients flow (`param.grad is not None`).
- **For simulation / numerical papers**: run a short trajectory (e.g., 10 steps) and verify stability, boundary conditions, and conserved quantities (e.g., mass/energy conservation, monotonic residual decay, or convergence on a toy analytical case).

### 7. Common pitfalls (Markdown)
A cell listing what typically goes wrong when implementing this paper:

```markdown
## Common Pitfalls

1. **Pre-norm vs post-norm**: The paper's figure shows post-norm but experiments
   use pre-norm. This significantly affects training stability. [§3.2]

2. **Attention scale factor**: Must divide by √d_k, not √d_model. If using
   multi-head attention, d_k = d_model / n_heads. [§3.2, Eq. 1]

3. **Positional encoding**: The sinusoidal encoding uses specific frequencies.
   Off-by-one errors in the position index are common. [§3.5]

4. **Label smoothing**: The paper uses ε=0.1 label smoothing. PyTorch's
   CrossEntropyLoss does not support this directly — you need a custom
   implementation. [§5.4]

5. **Learning rate schedule**: The warmup schedule has a specific formula.
   Using a generic linear warmup gives different results. [§5.3]
```

---

## Notebook generation rules

1. **Everything must run on CPU.** No GPU required. Use tiny dimensions.
2. **No external data needed.** All inputs are synthetic arrays, toy initial conditions, or random tensors.
3. **No full training or production-scale simulation.** Just verify shapes, invariants, gradients (if applicable), and basic numerics.
4. **Each cell should be self-contained enough to understand.** Imports can be at the top, but each section should be readable on its own.
5. **Markdown cells should quote the paper directly.** Don't paraphrase — use exact quotes with section references.
6. **Sanity checks should be assertions, not just prints.** Assert the expected shapes, finiteness, or invariant bounds so failures are loud.
7. **Use the paper's variable names in code.** If the paper uses Q, K, V or u, Δt, ν — the notebook code should too.

---

## Mode-specific behavior

### minimal mode
Standard notebook as described above.

### educational mode
Add additional cells:
- Before each component: a "Background" markdown cell explaining the underlying concept (e.g., what is attention, or what is a CFL condition / symplectic integrator?) for readers who are learning
- After each sanity check: a "What would happen if..." cell exploring edge cases (e.g., removing the attention scale factor, or exceeding the CFL step limit)
- A "Further Reading" section at the end pointing to tutorials and explanations

### full mode
Same as minimal but includes:
- Full data/initial-condition setup example (with mock data or benchmark initial state)
- Complete training loop (3-5 steps) OR multi-step simulation run with diagnostics
- Evaluation metric / error-norm computation on toy/synthetic outputs

---

## Self-check

- [ ] Notebook runs end-to-end without errors (all cells execute)
- [ ] All assertion-based sanity checks pass
- [ ] Every paper section relevant to the implementation is quoted
- [ ] Toy dimensions are used throughout (runs on CPU in seconds)
- [ ] Common pitfalls section exists and is genuinely useful
- [ ] No external data or GPU required
