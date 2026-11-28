"""Published plasticity-window functional: exact lag separation and trace closure."""
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import sympy as sp

HERE = Path(__file__).resolve().parent
PILE = HERE.parents[1]
PDF = HERE / 'sources/gale_2022_primary.pdf'
DATA = PILE / 'downloads/incoming/Flesch_Nagy_etal_HebbCL-main/utils/data.py'


def bind(p):
    return {'path': str(p.resolve()), 'sha256': hashlib.sha256(p.read_bytes()).hexdigest()}


def mean(values):
    return sum(values) / len(values)


def past_trace(values, r):
    """E(t)=sum_(k>=1) r^k values(t-k), at a periodic steady state."""
    n = len(values)
    initial = sum(r**k * values[-k] for k in range(1, n+1)) / (1-r**n)
    result, value = [], initial
    for x in values:
        result.append(value)
        value = r*(value+x)
    assert value == initial
    return result


def main():
    # Declared temporal readout probes; not claimed to solve the whole spatial model.
    A = list(map(F, [3, 2, 1, 2]))
    U = {'plus': list(map(F, [2, 3, 2, 1])), 'minus': list(map(F, [2, 1, 2, 3]))}
    r = F(1, 2)
    EA = past_trace(A, r)
    results, states = {}, []
    for name, values in U.items():
        EU = past_trace(values, r)
        point_learning = [u*ea-a*eu for u, a, ea, eu in zip(values, A, EA, EU)]
        # Infinite weighted lag sum reduced exactly using the four-sample period.
        lag = sum(r**k * (mean([values[(i+k) % 4]*A[i] for i in range(4)])-
                                mean([values[(i-k) % 4]*A[i] for i in range(4)]))
                  for k in range(1, 5)) / (1-r**4)
        assert mean(point_learning) == lag
        # Current-inclusive normalized EMA is the original source's recurrence form.
        z_previous = [(1-r)/r * v for v in EU]
        z_after = [(1-r)*u+r*z for u, z in zip(values, z_previous)]
        assert all(z_after[i] == z_previous[(i+1) % 4] for i in range(4))
        results[name] = {'activity': list(map(str, values)), 'past_activity_trace': list(map(str, EU)),
                         'point_learning': list(map(str, point_learning)), 'period_mean_learning': str(lag),
                         'same_time_cross_moment': str(mean([u*a for u, a in zip(values, A)]))}
        states.append({'id': name+'_phase_zero', 'values': [str(A[0]), str(values[0]), str(EA[0]), str(EU[0])]})

    # Independent continuous-time calculation, with the time-domain Eq2.10 amplitude.
    t, s = sp.symbols('t s', real=True)
    continuous = {}
    for name, sign in [('plus', 1), ('minus', -1)]:
        corr = sp.simplify(sp.integrate((2+sign*sp.sin(t+s))*(2+sp.cos(t)), (t, 0, 2*sp.pi))/(2*sp.pi))
        functional = sp.simplify(sp.integrate(sp.exp(-s)*(corr-corr.subs(s, -s)), (s, 0, sp.oo)))
        # Stationary exponential traces solve dz/dt=activity-z, tp=1.
        zA = 2 + (sp.cos(t)+sp.sin(t))/2
        zU = 2 + sign*(sp.sin(t)-sp.cos(t))/2
        Uc, Ac = 2+sign*sp.sin(t), 2+sp.cos(t)
        assert sp.simplify(sp.diff(zA, t)-(Ac-zA)) == 0
        assert sp.simplify(sp.diff(zU, t)-(Uc-zU)) == 0
        trace_read = sp.simplify(sp.integrate(Uc*zA-Ac*zU, (t, 0, 2*sp.pi))/(2*sp.pi))
        assert trace_read == functional
        continuous[name] = {'lag_correlation': str(corr), 'window_integral': str(functional), 'trace_readout': str(trace_read)}

    checks = {
        'same_all_instantaneous_discrete_joint_statistics': Counter(zip(A,U['plus'])) == Counter(zip(A,U['minus'])),
        'same_current_activity_at_selected_phase': states[0]['values'][:2] == states[1]['values'][:2],
        'different_hidden_traces_at_selected_phase': states[0]['values'][2:] != states[1]['values'][2:],
        'opposite_nonzero_discrete_plasticity': F(results['plus']['period_mean_learning']) == -F(results['minus']['period_mean_learning']) != 0,
        'discrete_lag_sum_equals_trace_realization': True,
        'continuous_window_integral_equals_trace_realization': True,
        'continuous_opposite_signs': continuous['plus']['window_integral'] == '1/2' and continuous['minus']['window_integral'] == '-1/2',
        'ema_history_operator_relation_verified': True,
    }
    axes = ['presynaptic_rate', 'postsynaptic_rate', 'presynaptic_past_trace', 'postsynaptic_past_trace']
    case = {'schema': 'pie-readout-transport-case-v0.1',
            'scope': {'domain': 'published_plasticity_temporal_functional_probe', 'basis': 'current_rates_and_exponential_past_traces', 'units': 'declared_rate_and_discrete_trace_units'},
            'sources': [bind(PDF), bind(Path(__file__))], 'input_axes': axes,
            'stages': [{'id': 'retain_current_rates_and_history', 'input_axes': axes, 'output_axes': axes,
                        'matrix': [[int(i==j) for j in range(4)] for i in range(4)]}],
            'visible_rows': [0, 1], 'residue_rows': [2, 3], 'states': states,
            'order_test': {'source_terms': [{'coefficient': 1, 'powers': [0,1,1,0]}, {'coefficient': -1, 'powers': [1,0,0,1]}], 'visible_terms': [{'coefficient': 0, 'powers': [0,0]}]}}
    # The supplied zero visible candidate is a negative factorization control.
    # Equal visible states with different source values independently refute all
    # current-rate-only functions on this pair, beyond this one polynomial test.
    result = {'schema': 'published-field-history-closure-witness-v0.1', 'passed': all(checks.values()),
              'source_bindings': [bind(PDF), bind(DATA), bind(Path(__file__))],
              'source_equations': {'activity': 'Gale et al.2022 Eq2.3 p5', 'plasticity': 'Eq2.6 p6', 'frequency_readout': 'Eq2.7 p6', 'window': 'Eq2.10 p7'},
              'convention': 'C_UA(s)=period_average U(t+s)A(t); H(s)=sign(s)*exp(-abs(s)) for continuous control. This declared conventional lag reading is not a silent correction of printed clock arguments.',
              'discrete_controls': results, 'continuous_controls': continuous,
              'continuous_trace_identity': 'integral H(s)C_UA(s) ds = A_H*t_p*average(U*z_A-A*z_U), t_p*dz_A/dt=A-z_A and analogously for U, at stationary history.',
              'discrete_trace_identity': 'E(t+1)=r*(E(t)+a(t)); E(t)=r/(1-r)*z(t-1), z(t)=(1-r)*a(t)+r*z(t-1).',
              'checks': checks, 'scope': 'Algebraic probes of the published temporal plasticity functional and an exact trace realization. Periodic probes are not full spatial-field solutions or fitted biological data; the source Oja/SGD model is unchanged.',
              'not_equated': ['Flesch task EMA and biological plasticity time scales', 'Oja normalization and field linear decay', 'Instantaneous Oja learning and antisymmetric lag-dependent learning'],
              'convention_residue': ['Figure1 T=epsilon*t conflicts with the sentence following Eq2.3 t=epsilon*T.', 'Fourier-window normalization is derived here from Eq2.10, not silently identified with the amplitude convention of Eq2.11–2.12.']}
    assert result['passed'], result
    for name, value in [('RESULT.json',result), ('READOUT_CASE.json',case)]:
        (HERE/name).write_text(json.dumps(value,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'passed': True, 'checks': len(checks), 'discrete_learning': {k:v['period_mean_learning'] for k,v in results.items()}, 'continuous_learning': {k:v['window_integral'] for k,v in continuous.items()}}))


if __name__ == '__main__':
    main()
