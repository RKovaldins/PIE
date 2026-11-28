# Human-coupled construction without a neural runtime

The browser pile was recovered from its actual ConstructPile return, not inferred from its name. Its manuscript-level model is at /actual_results/0/pile in the bound return. The named installed-runtime folder holds its generic structural-family auxiliary; that auxiliary alone is not the chapter4–5 mathematical construction.

Recovered source roles:
- scalar_periodization / mono_lift: observable quotient, kernel and controlled section are distinct.
- poly_jets / E_poly: repeated factors require derivative observations.
- theta_zeta / E_theta_mellin: equal kernels are a condition for the induced injection.
- E_iso_theta: actions must intertwine the quotient.
- structure_II / E_charts: local charts require compatible overlap and topology.
These are source-recorded browser interpretations of the manuscript, not independent validation of all chapter results.

## Answer identifiability does not require mechanism identifiability

Let M be the admitted construction family, E_t its accumulated interaction readout, and Q the requested result. The result can be determined when
\[
E_t(m_1)=E_t(m_2)\Longrightarrow Q(m_1)=Q(m_2).
\]
E_t need not identify a unique m. On a supplied linear carrier,
\[
\ker E_t\subseteq\ker Q
\quad\text{can hold while}\quad
\ker E_t\ne0.
\]
Equivalently, Q factors through the observable quotient. Equal kernels are stronger: they identify the same quotient distinctions. The experiment needs kernel inclusion for one task, not full inversion.

An allowed interaction produces an observation and restricts the surviving family:
\[
\mathcal M_{t+1}=\{m\in\mathcal M_t:E_{a_t}(m)=y_t\}.
\]
The human supplies the purpose, admissible changes and actual observations. The deterministic apparatus computes unresolved distinctions, selects a separating available probe, constructs an answer when justified and returns the remaining ambiguity. No neural model or token generation is required by this finite loop.

“Never recover the mechanism” has a precise relative meaning: if all admitted interactions agree for two constructions, no adaptive repetition of those interactions can distinguish them. A new aperture/intervention may break that equivalence. Absolute unknowability is not established.

## Analytic continuation is a specific case, not the definition of all this

An exact holomorphic germ determines at most one holomorphic continuation on a fixed connected domain where such a continuation exists. This does not identify an underlying physical implementation or generative mechanism. Finite noisy observations are not an exact germ, and uniqueness does not by itself establish stable reconstruction.

The construction below is an exact finite quotient/jet experiment. It is not represented as a general analytic-continuation algorithm. Its relation to the browser pile is the executable quotient, jet and intertwining condition, not a shared phrase.

## Executed quotient/jet construction

Admit polynomials of degree at most4 and the repeated-root modulus
\[
m(z)=z^2(z-1).
\]
Use the declared observation aperture
\[
Jf=(f(0),f'(0),f(1)).
\]
The polynomial ideal gives a nontrivial observational kernel:
\[
J(f+mh)=Jf
\]
whenever the product remains in the admitted carrier. The allowed three probes therefore leave two coefficient dimensions unidentified.

The task is explicitly the value at2 of the remainder modulo m. It is **not** the unknown raw value f(2).
Writing the quotient representative r=a+bz+cz² and using its jet constraints yields
\[
r(2)=4f(1)-3f(0)-2f'(0).
\]
The runtime derives this combination by row-space membership and a linear solve. It does not contain this answer formula as a lookup.

After f(0)=3 and f(1)=10, the task remains ambiguous. The algorithm selects the available derivative probe. The simulated external response f'(0)=2 gives r(2)=27, with source nullity still2. Perturbing that response to3 gives25.

Two different admitted sources,
\[
f=3+2z+5z^2,\qquad \tilde f=f+z^2(z-1),
\]
agree on every admitted observation and yield the same quotient answer, but their raw values at2 are27 and31. The runtime returns NEEDS_NEW_APERTURE for the raw task rather than treating its chosen quotient representative as the hidden source.

Differentiation also exposes the difference:
\[
D(\tilde f-f)=3z^2-2z\notin(m).
\]
Thus the old quotient cannot automatically carry that new operation. The runtime detects the resulting unresolved task. This is a concrete join to the preceding continuation constructor's fibre-respecting-action condition.

## Actual runtime and interface

inquiry_loop.py uses standard Python and SymPy only. It has no neural weights, API client, LLM callback or language model in the decision loop.

Its input is a JSON request:
- state: degree, modulus coefficients, allowed value/derivative probes, accepted observations and retained conflicts;
- query: quotient_value or raw_value, rational point, optional nonnegative after_derivative count;
- observations: newly externally supplied probe/value returns.

Its output contains actual observation returns, an identified answer with witness weights or a separating null direction and next available probe, plus successor_state. A caller can save that state for the next interaction. Conflicting observations are retained without overwriting the accepted constraints; restart reconstructs both accepted evidence and recorded contradictions.

HUMAN_REQUEST.json is a runnable example. The operator may change the question and supply new observations. Its example measurements are simulated fixtures, not evidence of a human trial.

Run using the PIE Python:
inquiry_loop.py HUMAN_REQUEST.json

interaction_controls.py executes ten meaningful checks, including answer-before-full-source, probe selection, hidden-source separation, a new operation, response perturbation, restart and retained conflicts. All passed. The JSON interface itself was executed separately.

## Scope and continuing pressure

The demonstrated capability is task-relative growth in determined answers through interaction. It is an implemented mathematical instrument, not a claim to general intelligence or a replacement name for an LLM.

The carrier, possible probes and query language are supplied. Human revision of those boundaries is part of the intended coupled process. Automatically recovering new nonlinear carriers or unrestricted semantic operations remains open. No installed gremlin/backend, governing core or browser-owned OpenCode code was modified.

The useful architectural result is that a replaceable neural generator is not logically necessary for this part: durable evidence, exact constraints, probe construction, quotient recovery and consequential returns can form the operational loop. The person need not recover the whole hidden construction to use a determined observable answer, and the instrument need not imitate a person.
