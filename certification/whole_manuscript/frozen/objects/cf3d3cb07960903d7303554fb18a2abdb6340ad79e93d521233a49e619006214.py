"""Port adapters for the existing four-tool cross-lane research composition.

The original tool mathematics/builders are reused. This realization is explicitly
the retained original workflow, not arbitrary-lane or scientific certification.
"""
from pathlib import Path
from .operation_adapters import load

RUNTIME = Path(__file__).resolve().parents[3]


def tool(name):
    return load(RUNTIME / 'tools' / name)


def freeze_lanes(payload, *, root, runtime_python=None):
    if payload.get('run_original_workflow') is not True:
        raise ValueError('Explicitly select this retained original two-lane workflow')
    module = tool('run_cross_lane_freeze_probe_compare_v0_1.py')
    operator = module.load_operator_module(module.OPERATOR_PATH)
    a = module.build_user_sigma(operator)
    b = module.build_nouser_sigma(operator)
    return {'port': 'FrozenLaneComparison', 'a': a, 'b': b,
            'compare': module.build_receipt(a, b), 'frozen_lanes': True}


def transport_lanes(payload, *, root, runtime_python=None):
    if payload.get('port') != 'FrozenLaneComparison':
        raise ValueError('Transport requires the actual prior frozen comparison')
    module = tool('run_cross_lane_transfer_package_v0_1.py')
    compare = payload['compare']
    transfer = {'schema': 'cross_lane_transfer_package_v0_1', 'current_carrier': 'Delta_Z_transported',
        'weak': module.build_weak(compare), 'medium': module.build_medium(compare),
        'strong': module.build_strong(compare, payload['a'], payload['b']),
        'alignment_quotient': module.build_alignment_view(compare['transport_compare']),
        'package_paths': {name + '_json': 'memory://retained-cross-lane/' + name for name in ('weak', 'medium', 'strong')}}
    return dict(payload, port='TransportedLanes', transfer=transfer, lanes_transported=True)


def compare_lanes(payload, *, root, runtime_python=None):
    if payload.get('port') != 'TransportedLanes':
        raise ValueError('Comparator requires actual transported lane objects')
    module = tool('run_cross_lane_comparator_apparatus_v0_1.py')
    comparator = module.build_comparator(payload['compare'], payload['transfer'], payload['a'], payload['b'])
    debt = module.build_debt(comparator)
    audit = module.build_audit(comparator, debt)
    if audit.get('verdict') != 'COMPARATOR_OBJECT_LAWFUL':
        raise ValueError('Existing comparator audit did not pass')
    return dict(payload, port='AuditedLaneComparator', comparator=comparator, debt=debt, audit=audit, comparator_audited=True)


def hessian_lanes(payload, *, root, runtime_python=None):
    if payload.get('port') != 'AuditedLaneComparator':
        raise ValueError('Hessian requires the actual audited comparator/debt')
    module = tool('run_cross_lane_hessian_upgrade_v0_1.py')
    value = module.build_receipt(payload['compare'], payload['comparator'], payload['debt'], payload['a'], payload['b'])
    if value.get('verdict') != 'D_AB_ORDER2_FACE_BUILT':
        raise ValueError('Existing Hessian construction did not return its order-2 face')
    return {'port': 'CrossLaneHessianReturn', 'cross_lane_hessian_built': True,
        'comparator_audit': payload['audit'], 'hessian': value,
        'scope': 'RETAINED_ORIGINAL_TWO_LANE_TOOL_COMPOSITION_NOT_GENERAL_SCIENTIFIC_CERTIFICATION',
        'original_tool_outputs_overwritten': False}
