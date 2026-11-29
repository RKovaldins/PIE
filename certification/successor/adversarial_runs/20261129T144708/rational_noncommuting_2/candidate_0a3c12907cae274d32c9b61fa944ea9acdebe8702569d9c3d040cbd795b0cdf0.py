from fractions import Fraction
DATA = {'frame': {'dimension': 2, 'rank': 2, 'hidden_dimension': 0, 'frame': [['1', '0'], ['0', '1']], 'projector': [['1', '0'], ['0', '1']], 'actions': {'a': [['2/3', '1'], ['1', '2']], 'b': [['1/2', '0'], ['-1/2', '1/2']]}, 'queries': {'task': ['1/5', '-2/5']}, 'closure_ranks': [1, 2], 'condition': 'R A_a = reduced_A_a R for each declared action', 'metric': 'declared Euclidean coefficient metric; not a recovered physical metric'}, 'coordinates': ['2/7', '0'], 'contract_digest': 'd2fdba151683781a725a0ea8675372c6c568788248a86708b05ad3eecd5232fa'}
_state = []
def reset():
    global _state
    _state = [Fraction(v) for v in DATA['coordinates']]
def apply(action):
    global _state
    a = DATA['frame']['actions'][action]
    _state = [sum(Fraction(v)*x for v,x in zip(row,_state)) for row in a]
def read(query):
    return sum(Fraction(v)*x for v,x in zip(DATA['frame']['queries'][query],_state))
reset()
