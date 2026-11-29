from fractions import Fraction
DATA = {'frame': {'dimension': 4, 'rank': 2, 'hidden_dimension': 2, 'frame': [['1', '0', '0', '0'], ['0', '1', '0', '0']], 'projector': [['1', '0', '0', '0'], ['0', '1', '0', '0'], ['0', '0', '0', '0'], ['0', '0', '0', '0']], 'actions': {'a': [['1', '1'], ['0', '1']]}, 'queries': {'task': ['1', '2']}, 'closure_ranks': [1, 2], 'condition': 'R A_a = reduced_A_a R for each declared action', 'metric': 'declared Euclidean coefficient metric; not a recovered physical metric'}, 'coordinates': ['2/3', '-5/7'], 'contract_digest': 'b23e805f41ba6cfab9273b629e30fc6a0db38a0fb52bf851f17f88bf2afadf0d'}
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
