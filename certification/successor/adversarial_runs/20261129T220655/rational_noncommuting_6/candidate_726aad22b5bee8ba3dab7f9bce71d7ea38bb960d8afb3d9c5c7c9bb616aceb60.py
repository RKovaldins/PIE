from fractions import Fraction
DATA = {'frame': {'dimension': 6, 'rank': 6, 'hidden_dimension': 0, 'frame': [['1', '0', '0', '0', '0', '0'], ['0', '1', '0', '0', '0', '0'], ['0', '0', '1', '0', '0', '0'], ['0', '0', '0', '1', '0', '0'], ['0', '0', '0', '0', '1', '0'], ['0', '0', '0', '0', '0', '1']], 'projector': [['1', '0', '0', '0', '0', '0'], ['0', '1', '0', '0', '0', '0'], ['0', '0', '1', '0', '0', '0'], ['0', '0', '0', '1', '0', '0'], ['0', '0', '0', '0', '1', '0'], ['0', '0', '0', '0', '0', '1']], 'actions': {'a': [['2/3', '1', '0', '0', '0', '0'], ['0', '2', '1', '0', '0', '0'], ['0', '0', '4', '1', '0', '0'], ['0', '0', '0', '20/3', '1', '0'], ['0', '0', '0', '0', '10', '1'], ['1', '0', '0', '0', '0', '14']], 'b': [['1/2', '0', '0', '0', '0', '0'], ['-1/2', '1/2', '0', '0', '0', '0'], ['1/2', '-1/2', '1/2', '0', '0', '0'], ['-1/2', '1/2', '-1/2', '1/2', '0', '0'], ['1/2', '-1/2', '1/2', '-1/2', '1/2', '0'], ['-1/2', '1/2', '-1/2', '1/2', '-1/2', '1/2']]}, 'queries': {'task': ['1/5', '-2/5', '3/5', '-4/5', '1', '-6/5']}, 'closure_ranks': [1, 3, 6], 'condition': 'R A_a = reduced_A_a R for each declared action', 'metric': 'declared Euclidean coefficient metric; not a recovered physical metric'}, 'coordinates': ['2/7', '0', '0', '2/7', '6/7', '12/7'], 'contract_digest': '0cda302d614b4fab2aa2f3d986aeab05c36f94fe374ea78d39c49b8597eeffc7'}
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
