"""
{{PAPER_TITLE}} — Simulation / Solver Driver

Paper: {{PAPER_SOURCE}}
Implements: {{SIMULATION_DESCRIPTION}}

Section references:
  {{§SECTION}} — {{DESCRIPTION}}

Note:
  Use this template for time-stepping simulations, iterative solvers,
  Monte Carlo runs, ODE/PDE integrators, or agent-based simulations.
  For neural network / surrogate model optimization, use train_template.py.
"""

from typing import Any, Dict, List
import yaml

from src.model import {{MAIN_CLASS}}, {{CONFIG_CLASS}}
from src.data import build_domain, build_initial_state, apply_boundary_conditions


def load_config(config_path: str = "configs/base.yaml") -> dict:
    """Load simulation configuration."""
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def check_stability(state: Any, config: dict) -> None:
    """§{{SECTION}} — Verify numerical stability / invariant bounds (e.g., CFL condition).

    "{{Quote about stability condition or [UNSPECIFIED]}}"
    """
    pass  # REPLACE if paper specifies a stability condition


def run_simulation(config_path: str = "configs/base.yaml") -> Dict[str, Any]:
    """Execute the simulation / iterative solver loop.

    §{{SECTION}}, Algorithm {{N}} — "{{Summary of simulation procedure}}"
    """
    config = load_config(config_path)

    # Build system / solver
    system_config = {{CONFIG_CLASS}}(
        # REPLACE: populate from config["system"]
    )
    system = {{MAIN_CLASS}}(system_config)

    # Build domain and initial state
    domain = build_domain(config)
    state = build_initial_state(domain, config)
    state = apply_boundary_conditions(state, domain, config)

    # Time-stepping / iteration settings
    solver_cfg = config.get("solver", {})
    dt = solver_cfg["dt"]                # §{{SECTION}} — time step
    t_end = solver_cfg["t_end"]          # §{{SECTION}} — end time
    tolerance = solver_cfg.get("tolerance", 1e-6)
    check_every = config.get("eval", {}).get("check_every", 100)

    check_stability(state, config)

    t = 0.0
    step = 0
    history: List[Dict[str, Any]] = []

    print(f"Starting simulation: dt={dt}, t_end={t_end}")

    # §{{SECTION}}, Algorithm {{N}} — main solver / time-stepping loop
    while t < t_end:
        next_state = system.step(state, dt=dt, t=t)
        next_state = apply_boundary_conditions(next_state, domain, config)

        # Optional steady-state / iterative convergence check
        # residual = ...
        # if residual < tolerance:
        #     state = next_state
        #     break

        state = next_state
        t += dt
        step += 1

        if step % check_every == 0:
            # Record lightweight diagnostics (e.g., residual, conserved quantities)
            print(f"Step {step} | t = {t:.6g}")

    return {
        "final_state": state,
        "domain": domain,
        "steps": step,
        "final_time": t,
        "history": history,
    }


if __name__ == "__main__":
    run_simulation()
