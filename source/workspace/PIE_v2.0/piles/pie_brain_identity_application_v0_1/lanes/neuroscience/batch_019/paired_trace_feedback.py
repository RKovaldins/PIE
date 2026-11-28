"""Complete paired-trace derivative for one frozen-S Gale activity mode.

This is a bounded receiver calculation, not a replacement for the source model.
It uses only the Python standard library and writes the batch-019 packet.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import math


HERE = Path(__file__).resolve().parent
PILE = HERE.parents[2]
COMPARISON = PILE / "comparisons" / "kernel_plasticity_001"
FIELD = PILE / "research" / "published_field_closure_001"
PREVIOUS = HERE.parent / "batch_018"

SOURCE_PATHS = [
    COMPARISON / "RESULT.json",
    COMPARISON / "REPORT.md",
    COMPARISON / "NEXT_PRESSURE.md",
    COMPARISON / "LAG_LOOP_RESULT.json",
    FIELD / "trace_probe.py",
    FIELD / "RESULT.json",
    FIELD / "sources" / "gale_2022_primary.pdf",
    PREVIOUS / "RESULTS.json",
]


def bind(path: Path) -> dict:
    return {
        "path": str(path.resolve()),
        "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
    }


def write_json(path: Path, value: dict) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=False) + "\n", encoding="utf-8")


@dataclass(frozen=True)
class Parameters:
    # Gale Table 2 / Section 3.1 parameters used by the receiver.
    tau: float = 0.1
    tau_prime: float = 100.0
    trace_tau: float = 1.0
    plastic_decay_lambda: float = 0.001
    q_max: float = 1.0
    beta: float = 0.26
    theta: float = -45.0
    baseline_u: float = -58.0
    r1_mm: float = 0.129
    r2_mm: float = 0.136
    R1: float = 1.08
    # Explicit bounded stationary drive and selected spatial-mode measure.
    A0: float = 0.5
    A1: float = 0.25
    omega: float = 2.0
    spatial_measure: float = 1.0
    sample_S: float = 0.2
    A_plus: float = 1.0


def derived(p: Parameters) -> dict:
    q0 = p.q_max / (1.0 + math.exp(-p.beta * (p.baseline_u - p.theta)))
    qp = p.beta * q0 * (1.0 - q0 / p.q_max)
    # Unit-normalized periodic uniform mode phi_0=1: k=0.
    w_hat_0 = p.r1_mm - p.R1 * p.r2_mm
    alpha = 1.0 - qp * w_hat_0
    return {
        "Q0": q0,
        "Q_prime": qp,
        "W_hat_k0": w_hat_0,
        "alpha": alpha,
        "activity_decay_per_second": alpha / p.tau,
    }


def activity_coefficients(p: Parameters, S: float, orientation: int = 1) -> dict:
    """U(t)=U0+Uc*cos(omega*t)+Us*sin(omega*t) in the linear response."""
    d = derived(p)
    alpha, qp = d["alpha"], d["Q_prime"]
    denom = alpha * alpha + (p.tau * p.omega) ** 2
    return {
        "U0": d["Q0"] + S * qp * p.spatial_measure * p.A0 / alpha,
        "Uc": S * qp * p.spatial_measure * p.A1 * alpha / denom,
        "Us": orientation * S * qp * p.spatial_measure * p.A1 * p.tau * p.omega / denom,
    }


def trace_coefficients(f0: float, fc: float, fs: float, omega: float, trace_tau: float) -> dict:
    """Stationary z for trace_tau*z_dot=f-z, in constant/cos/sin coordinates."""
    x = omega * trace_tau
    denom = 1.0 + x * x
    return {
        "z0": f0,
        "zc": (fc - x * fs) / denom,
        "zs": (fs + x * fc) / denom,
    }


def paired_components(
    p: Parameters, S: float, rule: str, orientation: int = 1
) -> dict:
    """Return positive and negative lobe pressures and their exact S derivatives."""
    if rule not in {"CDP", "STDP"}:
        raise ValueError(rule)
    a_minus = p.A_plus if rule == "CDP" else -p.A_plus
    d = derived(p)
    alpha, qp = d["alpha"], d["Q_prime"]
    x = p.omega * p.trace_tau
    response_denom = alpha * alpha + (p.tau * p.omega) ** 2
    trace_denom = 1.0 + x * x

    base_cross = d["Q0"] * p.A0
    dcross_dS = qp * p.spatial_measure * p.A0 * p.A0 / alpha
    harmonic_scale = (
        qp
        * p.spatial_measure
        * p.A1
        * p.A1
        / (2.0 * response_denom * trace_denom)
    )
    plus_harmonic_derivative = harmonic_scale * (
        alpha + orientation * p.tau * p.omega * x
    )
    minus_harmonic_derivative = harmonic_scale * (
        alpha - orientation * p.tau * p.omega * x
    )
    dplus = p.A_plus * p.trace_tau * (dcross_dS + plus_harmonic_derivative)
    dminus = a_minus * p.trace_tau * (dcross_dS + minus_harmonic_derivative)
    pplus = p.A_plus * p.trace_tau * base_cross + S * dplus
    pminus = a_minus * p.trace_tau * base_cross + S * dminus
    return {
        "rule": rule,
        "A_positive": p.A_plus,
        "A_negative": a_minus,
        "positive_lobe": pplus,
        "negative_lobe": pminus,
        "P": pplus + pminus,
        "d_positive_lobe_dS": dplus,
        "d_negative_lobe_dS": dminus,
        "dP_dS": dplus + dminus,
        "P_prime_minus_lambda": dplus + dminus - p.plastic_decay_lambda,
        "slow_T_exponent": (dplus + dminus - p.plastic_decay_lambda) / p.tau_prime,
        "common_t_exponent": "rho*(P_prime-lambda)/tau_prime; rho=dT/dt>0 remains symbolic",
        "classification_for_positive_rho": (
            "grow" if dplus + dminus > p.plastic_decay_lambda else "decay"
        ),
    }


def periodic_trace_integration(
    p: Parameters,
    S: float,
    rule: str,
    orientation: int = 1,
    settling_periods: int = 24,
    steps_per_period: int = 4096,
) -> dict:
    """Direct RK4 integration of both stationary exponential traces."""
    if p.omega <= 0.0:
        raise ValueError("periodic integration requires omega>0")
    a_minus = p.A_plus if rule == "CDP" else -p.A_plus
    coeff = activity_coefficients(p, S, orientation)
    period = 2.0 * math.pi / p.omega
    dt = period / steps_per_period
    zA = zU = 0.0

    def rates(t: float, za: float, zu: float) -> tuple[float, float]:
        A = p.A0 + p.A1 * math.cos(p.omega * t)
        U = (
            coeff["U0"]
            + coeff["Uc"] * math.cos(p.omega * t)
            + coeff["Us"] * math.sin(p.omega * t)
        )
        return (A - za) / p.trace_tau, (U - zu) / p.trace_tau

    def step(t: float, za: float, zu: float) -> tuple[float, float]:
        k1a, k1u = rates(t, za, zu)
        k2a, k2u = rates(t + dt / 2, za + dt * k1a / 2, zu + dt * k1u / 2)
        k3a, k3u = rates(t + dt / 2, za + dt * k2a / 2, zu + dt * k2u / 2)
        k4a, k4u = rates(t + dt, za + dt * k3a, zu + dt * k3u)
        return (
            za + dt * (k1a + 2 * k2a + 2 * k3a + k4a) / 6,
            zu + dt * (k1u + 2 * k2u + 2 * k3u + k4u) / 6,
        )

    t = 0.0
    for _ in range(settling_periods * steps_per_period):
        zA, zU = step(t, zA, zU)
        t += dt

    sum_plus = sum_minus = 0.0
    for _ in range(steps_per_period):
        A = p.A0 + p.A1 * math.cos(p.omega * t)
        U = (
            coeff["U0"]
            + coeff["Uc"] * math.cos(p.omega * t)
            + coeff["Us"] * math.sin(p.omega * t)
        )
        sum_plus += U * zA
        sum_minus += A * zU
        zA, zU = step(t, zA, zU)
        t += dt
    pplus = p.A_plus * p.trace_tau * sum_plus / steps_per_period
    pminus = a_minus * p.trace_tau * sum_minus / steps_per_period
    return {
        "positive_lobe": pplus,
        "negative_lobe": pminus,
        "P": pplus + pminus,
        "settling_periods": settling_periods,
        "steps_per_period": steps_per_period,
    }


def direct_lag_quadrature(
    p: Parameters,
    S: float,
    rule: str,
    orientation: int = 1,
    cutoff_trace_times: float = 20.0,
    panels: int = 20000,
) -> dict:
    """Independent Simpson quadrature of both infinite-lag lobes, with a finite tail."""
    if panels % 2:
        raise ValueError("Simpson panels must be even")
    a_minus = p.A_plus if rule == "CDP" else -p.A_plus
    coeff = activity_coefficients(p, S, orientation)
    cutoff = cutoff_trace_times * p.trace_tau
    h = cutoff / panels

    def corr(s: float) -> float:
        return (
            coeff["U0"] * p.A0
            + 0.5
            * p.A1
            * (
                coeff["Uc"] * math.cos(p.omega * s)
                + coeff["Us"] * math.sin(p.omega * s)
            )
        )

    def integrate(sign: int) -> float:
        total = math.exp(0.0) * corr(0.0)
        total += math.exp(-cutoff / p.trace_tau) * corr(sign * cutoff)
        for i in range(1, panels):
            r = i * h
            total += (4.0 if i % 2 else 2.0) * math.exp(-r / p.trace_tau) * corr(sign * r)
        return total * h / 3.0

    pplus = p.A_plus * integrate(+1)
    pminus = a_minus * integrate(-1)
    return {
        "positive_lobe": pplus,
        "negative_lobe": pminus,
        "P": pplus + pminus,
        "cutoff_trace_times": cutoff_trace_times,
        "panels": panels,
        "omitted_tail_envelope": math.exp(-cutoff_trace_times),
    }


def errors(reference: dict, witness: dict) -> dict:
    return {
        name: abs(reference[name] - witness[name])
        for name in ("positive_lobe", "negative_lobe", "P")
    }


def main() -> None:
    p = Parameters()
    d = derived(p)
    cdp = paired_components(p, p.sample_S, "CDP")
    stdp = paired_components(p, p.sample_S, "STDP")
    cdp_trace = periodic_trace_integration(p, p.sample_S, "CDP")
    stdp_trace = periodic_trace_integration(p, p.sample_S, "STDP")
    cdp_lag = direct_lag_quadrature(p, p.sample_S, "CDP")
    stdp_lag = direct_lag_quadrature(p, p.sample_S, "STDP")

    h = 1e-6
    finite_difference = {}
    for rule in ("CDP", "STDP"):
        hi = paired_components(p, p.sample_S + h, rule)["P"]
        lo = paired_components(p, p.sample_S - h, rule)["P"]
        fd = (hi - lo) / (2.0 * h)
        exact = paired_components(p, p.sample_S, rule)["dP_dS"]
        finite_difference[rule] = {
            "finite_difference": fd,
            "analytic": exact,
            "absolute_error": abs(fd - exact),
        }

    constant = replace(p, A0=0.6, A1=0.0)
    constant_cdp = paired_components(constant, constant.sample_S, "CDP")
    constant_stdp = paired_components(constant, constant.sample_S, "STDP")
    reversed_cdp = paired_components(p, p.sample_S, "CDP", orientation=-1)
    reversed_stdp = paired_components(p, p.sample_S, "STDP", orientation=-1)
    low = replace(p, omega=1e-6)
    low_cdp = paired_components(low, low.sample_S, "CDP")
    low_stdp = paired_components(low, low.sample_S, "STDP")

    trace_errors = {
        "CDP": errors(cdp, cdp_trace),
        "STDP": errors(stdp, stdp_trace),
    }
    lag_errors = {
        "CDP": errors(cdp, cdp_lag),
        "STDP": errors(stdp, stdp_lag),
    }
    checks = {
        "bounded_positive_presynaptic_rate": p.A0 - abs(p.A1) >= 0 and p.A0 + abs(p.A1) <= p.q_max,
        "activity_mode_stable": d["alpha"] > 0,
        "both_trace_lobes_computed": all(
            math.isfinite(x)
            for x in (
                cdp["positive_lobe"], cdp["negative_lobe"],
                stdp["positive_lobe"], stdp["negative_lobe"],
            )
        ),
        "trace_ODE_matches_CDP": max(trace_errors["CDP"].values()) < 2e-7,
        "trace_ODE_matches_STDP": max(trace_errors["STDP"].values()) < 2e-7,
        "lag_quadrature_matches_CDP": max(lag_errors["CDP"].values()) < 2e-8,
        "lag_quadrature_matches_STDP": max(lag_errors["STDP"].values()) < 2e-8,
        "finite_difference_matches_both_derivatives": all(
            x["absolute_error"] < 1e-10 for x in finite_difference.values()
        ),
        "constant_drive_STDP_cancels": abs(constant_stdp["P"]) < 1e-15 and abs(constant_stdp["dP_dS"]) < 1e-15,
        "constant_drive_CDP_retains_both_lobes": constant_cdp["positive_lobe"] > 0 and constant_cdp["negative_lobe"] > 0,
        "phase_reversal_leaves_CDP_derivative": abs(reversed_cdp["dP_dS"] - cdp["dP_dS"]) < 1e-15,
        "phase_reversal_flips_STDP_derivative": abs(reversed_stdp["dP_dS"] + stdp["dP_dS"]) < 1e-15,
        "STDP_zero_frequency_cancellation": abs(low_stdp["dP_dS"]) < 1e-14,
        "CDP_grows_for_declared_control": cdp["classification_for_positive_rho"] == "grow",
        "STDP_decays_for_declared_control": stdp["classification_for_positive_rho"] == "decay",
    }
    assert all(checks.values()), {k: v for k, v in checks.items() if not v}

    formula = {
        "activity": "tau*x_dot + alpha*x = mu*S*(A0+A1*cos(omega*t)); U=Q0+Q_prime*x",
        "alpha": "1-Q_prime*W_hat(k); selected k=0",
        "frozen_S_response": "dU/dS=Q_prime*mu*[A0/alpha + A1*(alpha*cos(omega*t)+tau*omega*sin(omega*t))/(alpha^2+(tau*omega)^2)]",
        "correlation": "C_UA(s)=<U(t+s)A(t)>_period",
        "positive_lobe": "P_plus=A_plus*t_p*<U*z_A>",
        "negative_lobe": "P_minus=A_minus*t_p*<A*z_U>",
        "trace_equations": "t_p*z_A_dot=A-z_A; t_p*z_U_dot=U-z_U",
        "dP_plus_dS": "A_plus*t_p*Q_prime*mu*[A0^2/alpha + A1^2*(alpha+tau*omega^2*t_p)/(2*(alpha^2+(tau*omega)^2)*(1+(omega*t_p)^2))]",
        "dP_minus_dS": "A_minus*t_p*Q_prime*mu*[A0^2/alpha + A1^2*(alpha-tau*omega^2*t_p)/(2*(alpha^2+(tau*omega)^2)*(1+(omega*t_p)^2))]",
        "CDP_derivative": "2*A_plus*t_p*Q_prime*mu*A0^2/alpha + A_plus*t_p*Q_prime*mu*A1^2*alpha/[(alpha^2+(tau*omega)^2)*(1+(omega*t_p)^2)]",
        "STDP_derivative": "A_plus*t_p*Q_prime*mu*A1^2*tau*omega^2*t_p/[(alpha^2+(tau*omega)^2)*(1+(omega*t_p)^2)]",
        "averaged_plastic_mode": "tau_prime*d(delta_S)/dT=(P_prime-lambda)*delta_S",
        "common_clock": "d(delta_S)/dt=rho*(P_prime-lambda)/tau_prime*delta_S, rho=dT/dt>0 unbound",
    }

    results = {
        "schema": "gale-complete-paired-trace-feedback-v0.1",
        "passed": True,
        "scope": "One unit-normalized uniform spatial receiver mode and the first-order frozen-S periodic response; fixed recurrent W and plastic feed-forward S are preserved.",
        "source_model": {
            "activity": "Gale et al. 2022 Eq.2.3",
            "plasticity": "Gale et al. 2022 Eqs.2.6-2.7",
            "window": "Gale et al. 2022 Eq.2.10",
            "fixed_recurrent_operator": "W remains fixed",
            "plastic_operator": "S is the feed-forward pre-to-post coefficient",
        },
        "assumptions": {
            "baseline": "u0=-58 mV; an unmodeled constant background balances the baseline equation; x is the selected small perturbation.",
            "response_linearization": "Q(u0+x)=Q0+Q_prime*x to first order; all reported P(S) values are inside this declared linear receiver.",
            "spatial_mode_and_measure": "Periodic receiver of length L with inner product L^-1 integral dx; phi_0=1, k=0, norm one, mu=1. This is Lebesgue quadrature normalization, not learner atom probability mass.",
            "ensemble": "A(t)=0.5+0.25*cos(2t), hence 0.25<=A<=0.75; stationary phase is uniform on one period.",
            "frozen_S": "For each held S, activity and both traces are on their unique periodic steady state before period averaging.",
            "clocks": "t is the fast activity/trace clock in seconds; T is the slow plastic clock. rho=dT/dt remains symbolic because the source prints conflicting t/T relations.",
            "noise": "The additive plastic noise is conditioned to zero mean for the deterministic derivative.",
        },
        "parameters": asdict(p),
        "derived_parameters": d,
        "formulas": formula,
        "sample_pressures": {"CDP": cdp, "STDP": stdp},
        "validation": {
            "direct_periodic_trace_integration": {"CDP": cdp_trace, "STDP": stdp_trace, "absolute_errors": trace_errors},
            "independent_lag_quadrature": {"CDP": cdp_lag, "STDP": stdp_lag, "absolute_errors": lag_errors},
            "finite_difference": finite_difference,
        },
        "controls": {
            "constant_drive": {"parameters": asdict(constant), "CDP": constant_cdp, "STDP": constant_stdp},
            "correlation_phase_reversal": {
                "meaning": "Reflect only the odd lag component C(s)->C(-s); this is a sign control, not a second causal Gale solution.",
                "CDP": reversed_cdp,
                "STDP": reversed_stdp,
            },
            "near_zero_frequency": {
                "omega": low.omega,
                "CDP": low_cdp,
                "STDP": low_stdp,
                "order_of_limits": "For omega->0+ after period averaging, STDP is O(omega^2) and cancels. Setting omega=0 first makes A1 another constant and changes the averaging ensemble.",
            },
        },
        "stability_readout": {
            "criterion": "For rho>0, grow if P_prime>lambda, decay if P_prime<lambda, marginal if equal.",
            "CDP": cdp["classification_for_positive_rho"],
            "STDP": stdp["classification_for_positive_rho"],
            "physical_time_rate_residue": "rho is not numerically bound.",
        },
        "not_a_full_online_jacobian": "P_prime is the derivative of the periodic, frozen-S, trace-slaved average. A simultaneous online system has activity, z_A, z_U, S and forcing phase as live states, is time-periodic, and needs the common clock; its Floquet/Jacobian stability is not certified here.",
        "checks": checks,
        "routing_residue": "PIE returned only unrelated incremental-atlas and matched-Hessian intake forms. No task-specific chart, context.obligation, atlas refresh, or Hessian comparison was fabricated.",
        "field_hypothesis": "active_exploration_only",
    }
    write_json(HERE / "RESULTS.json", results)

    report = f"""# Batch 019 - complete paired-trace frozen-S feedback\n\n## Result\n\nFor the declared bounded stationary drive `A(t)=0.5+0.25 cos(2t)`, this batch differentiates the **complete two-lobe** Gale correlation functional. It does not substitute the scalar trace gain from batch 018. Both `P_plus` and `P_minus` are retained, independently checked by direct stationary trace integration and by lag quadrature.\n\nThe selected receiver is the unit-normalized uniform mode `phi_0=1` under `L^-1 integral dx`, so `k=0`, `mu=1`, and `W_hat(0)={d['W_hat_k0']:.12g}`. This normalized Lebesgue measure is not a learner probability atom. The fixed recurrent `W` only sets `alpha=1-Q'(u0)W_hat(0)={d['alpha']:.12g}`; `S` remains the plastic feed-forward coefficient.\n\n## Frozen-S response\n\nWith an unmodeled constant background balancing the baseline `u0=-58 mV`, the selected perturbation obeys\n\n`tau x_dot + alpha x = mu S [A0+A1 cos(omega t)]`,\n\nand `U=Q0+Q' x` to first order. Holding `S` until the periodic attractor is reached gives\n\n`dU/dS = Q' mu [A0/alpha + A1(alpha cos(omega t)+tau omega sin(omega t))/(alpha^2+(tau omega)^2)]`.\n\nThis is the actual frozen-S activity response used below, not an arbitrary modal coefficient.\n\n## Complete lobe derivative\n\nFor `C_UA(s)=<U(t+s)A(t)>`, the exponential traces satisfy\n\n`t_p z_A_dot=A-z_A`, `t_p z_U_dot=U-z_U`,\n\nand the two lobes are exactly\n\n`P_plus=A_plus t_p <U z_A>`, `P_minus=A_minus t_p <A z_U>`.\n\nWriting `x=omega t_p` and `D=alpha^2+(tau omega)^2`,\n\n`P_plus' = A_plus t_p Q' mu [A0^2/alpha + A1^2(alpha+tau omega x)/(2D(1+x^2))]`,\n\n`P_minus' = A_minus t_p Q' mu [A0^2/alpha + A1^2(alpha-tau omega x)/(2D(1+x^2))]`.\n\nThus CDP (`A_minus=A_plus`) keeps the even/DC part, while STDP (`A_minus=-A_plus`) cancels it and retains only the odd timing term:\n\n`P_CDP' = 2 A_plus t_p Q' mu A0^2/alpha + A_plus t_p Q' mu A1^2 alpha/[D(1+x^2)]`,\n\n`P_STDP' = A_plus t_p Q' mu A1^2 tau omega^2 t_p/[D(1+x^2)]`.\n\nAt `S={p.sample_S}`, the computed values are:\n\n- CDP: `P={cdp['P']:.12g}`, `P'={cdp['dP_dS']:.12g}`, `P'-lambda={cdp['P_prime_minus_lambda']:.12g}`;\n- STDP: `P={stdp['P']:.12g}`, `P'={stdp['dP_dS']:.12g}`, `P'-lambda={stdp['P_prime_minus_lambda']:.12g}`.\n\nBoth positive and negative lobe values are recorded separately in `RESULTS.json`.\n\n## Averaged plastic mode and clock boundary\n\nThe frozen-S averaged perturbation is\n\n`tau' d(delta S)/dT = (P'(S*)-lambda) delta S`.\n\nFor the declared unit-amplitude window, CDP grows and STDP decays. In a common fast clock the exponent is `rho(P'-lambda)/tau'`, with `rho=dT/dt>0`. Gale prints conflicting `T=epsilon t` and `t=epsilon T` relations, so `rho` is deliberately symbolic; no physical-time rate is claimed.\n\nThis scalar averaged derivative is **not** the simultaneous online full-system Jacobian. Online activity, both traces, plasticity, and forcing phase remain live; that time-periodic system requires a clock binding and a separate Floquet/Jacobian analysis.\n\n## Controls and validation\n\n- Direct RK4 integration of both trace ODEs agrees with both analytic lobes to at most `{max(max(v.values()) for v in trace_errors.values()):.3e}`.\n- Independent two-sided lag quadrature agrees to at most `{max(max(v.values()) for v in lag_errors.values()):.3e}`.\n- Centered finite differences agree with both analytic derivatives to at most `{max(v['absolute_error'] for v in finite_difference.values()):.3e}`.\n- Constant presynaptic drive makes the complete STDP pressure and derivative exactly zero although each unsigned lobe is nonzero; CDP retains both lobes.\n- Reflecting the odd correlation phase leaves CDP unchanged and reverses STDP. This is a sign control, not a second causal activity solution.\n- As `omega->0+` after period averaging, STDP is `O(omega^2)` and cancels. Setting `omega=0` before averaging instead folds `A1` into the constant drive and is a different ensemble.\n\n## Boundary\n\nThe primary source equations, fixed recurrent `W/J`, plastic feed-forward `S`, and complete lag memory are preserved. The field hypothesis remains active exploration only. No fixed-gate substrate, installed/core/shared-index mutation, unrelated atlas/Hessian action, fabricated PIE chart, Serena retry, delegation, or other-chat action occurred.\n"""
    (HERE / "REPORT.md").write_text(report, encoding="utf-8")

    contribution = {
        "schema": "pie-development-contribution-v0.1",
        "contribution_id": "neuroscience_batch_019_complete_paired_trace_feedback",
        "scope": "Bounded frozen-S derivative of the complete Gale CDP/STDP two-lobe functional for one explicit stationary harmonic receiver.",
        "recovered_connection": "fixed W -> periodic activity response -> both exponential lag traces -> averaged P(S) -> plastic feed-forward S",
        "new_executable_relation": formula,
        "tested_readout": {
            "CDP": {"dP_dS": cdp["dP_dS"], "relative_to_lambda": cdp["P_prime_minus_lambda"], "classification": "grow"},
            "STDP": {"dP_dS": stdp["dP_dS"], "relative_to_lambda": stdp["P_prime_minus_lambda"], "classification": "decay"},
        },
        "validation": {"checks_passed": sum(checks.values()), "checks_total": len(checks), "methods": ["direct trace ODE", "independent lag quadrature", "finite difference"]},
        "residue": ["rho=dT/dt remains symbolic", "simultaneous online Floquet/Jacobian not computed", "one receiver mode is not full spatial-field stability"],
        "field_hypothesis": "active_exploration_only",
        "mutation_boundary": "Only batch_019 is created; source models and repository-wide indices are unchanged.",
    }
    write_json(HERE / "DEVELOPMENT_CONTRIBUTION.json", contribution)

    source_bindings = {
        "schema": "source-bindings-v0.1",
        "bindings": [bind(path) for path in SOURCE_PATHS],
        "equation_bindings": {
            "activity": "Gale et al. 2022 Eq.2.3 p5",
            "plasticity": "Gale et al. 2022 Eq.2.6 p6",
            "frequency_readout": "Gale et al. 2022 Eq.2.7 p6",
            "window": "Gale et al. 2022 Eq.2.10 p7",
            "trace_identity": "published_field_closure_001/trace_probe.py",
        },
        "generated_artifacts": [
            bind(HERE / "paired_trace_feedback.py"),
            bind(HERE / "RESULTS.json"),
            bind(HERE / "REPORT.md"),
            bind(HERE / "DEVELOPMENT_CONTRIBUTION.json"),
        ],
        "tooling": "Python standard library only",
        "scope_guards": ["fixed recurrent W/J", "plastic feed-forward S", "complete paired lag traces", "symbolic common clock", "no source-model mutation"],
    }
    write_json(HERE / "SOURCE_BINDINGS.json", source_bindings)

    handoff = {
        "schema": "bounded-research-handoff-v0.1",
        "status": "complete",
        "owned_packet": str(HERE.resolve()),
        "scope": results["scope"],
        "integrity_witness": {"passed": True, "checks": checks},
        "artifact_bindings": [
            bind(HERE / "paired_trace_feedback.py"),
            bind(HERE / "RESULTS.json"),
            bind(HERE / "REPORT.md"),
            bind(HERE / "DEVELOPMENT_CONTRIBUTION.json"),
            bind(HERE / "SOURCE_BINDINGS.json"),
        ],
        "bounded_result": {
            "CDP": {"P_prime": cdp["dP_dS"], "P_prime_minus_lambda": cdp["P_prime_minus_lambda"], "mode": "grow"},
            "STDP": {"P_prime": stdp["dP_dS"], "P_prime_minus_lambda": stdp["P_prime_minus_lambda"], "mode": "decay"},
        },
        "open_residue": ["common-clock rho", "full online time-periodic Jacobian/Floquet problem", "other spatial modes and nonlinear response"],
        "routing_and_tooling_residue": results["routing_residue"],
        "field_hypothesis": "active_exploration_only",
        "mutation_boundary": "The six files in batch_019 are the only created artifacts.",
    }
    write_json(HERE / "HANDOFF.json", handoff)

    print(json.dumps({
        "passed": True,
        "checks": f"{sum(checks.values())}/{len(checks)}",
        "CDP": {"P_prime": cdp["dP_dS"], "mode": "grow"},
        "STDP": {"P_prime": stdp["dP_dS"], "mode": "decay"},
        "max_trace_error": max(max(v.values()) for v in trace_errors.values()),
        "max_lag_error": max(max(v.values()) for v in lag_errors.values()),
    }, indent=2))


if __name__ == "__main__":
    main()
