from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from tail_end_filter_v0_1 import TailEndFilter


ROOT = Path(__file__).resolve().parent
RUNS = ROOT / "runs"
RUNS.mkdir(parents=True, exist_ok=True)


def build_partition_estimates(true_g: np.ndarray, rng: np.random.Generator, step: int) -> np.ndarray:
    cloud = true_g + rng.normal(0.0, 0.03, size=(6, true_g.size))
    if step in {5, 9, 14}:
        outlier = np.array([[1.5, -1.25, 0.9]])
        cloud = np.vstack([cloud, outlier])
    return cloud


def run_case(name: str, process_cov: float) -> dict:
    rng = np.random.default_rng(11)
    true_g = np.array([3.1415, 2.7182, 1.6180], dtype=float)
    filt = TailEndFilter(g_dim=3, measurement_cov=1e-4, process_cov=process_cov, initial_cov=10.0)
    updates = []
    for step in range(1, 21):
        estimates = build_partition_estimates(true_g, rng, step)
        update = filt.update_robust_consensus(estimates, ransac_thresh=0.35)
        updates.append(
            {
                "step": step,
                **update.as_dict(),
            }
        )
    return {
        "name": name,
        "process_cov": process_cov,
        "final_estimate": filt.g_est.tolist(),
        "final_covariance_trace": float(np.trace(filt.P_cov)),
        "updates": updates,
    }


def main() -> int:
    payload = {
        "schema": "tail-end-filter-demo-v0.1",
        "cases": [
            run_case(name="collapse_without_process_floor", process_cov=0.0),
            run_case(name="steady_state_with_process_floor", process_cov=1e-5),
        ],
        "read": {
            "collapse_without_process_floor": "covariance keeps shrinking because no persistent disturbance is admitted",
            "steady_state_with_process_floor": "covariance approaches a nonzero floor because process disturbance is explicitly admitted",
        },
    }
    out = RUNS / 'tail_end_filter_demo_v0_1.json'
    out.write_text(json.dumps(payload, indent=2), encoding='utf-8')
    print(f'WROTE {out}')
    for case in payload['cases']:
        print(case['name'])
        print(f"  final_covariance_trace = {case['final_covariance_trace']:.8f}")
        print(f"  final_estimate = {np.round(np.array(case['final_estimate']), 6)}")
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
