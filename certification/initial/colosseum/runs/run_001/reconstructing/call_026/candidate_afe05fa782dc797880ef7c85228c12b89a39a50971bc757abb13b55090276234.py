from fractions import Fraction
DATA = {'frame': {'dimension': 4, 'rank': 4, 'hidden_dimension': 0, 'frame': [['1', '0', '0', '0'], ['0', '1', '0', '0'], ['0', '0', '1', '0'], ['0', '0', '0', '1']], 'projector': [['1', '0', '0', '0'], ['0', '1', '0', '0'], ['0', '0', '1', '0'], ['0', '0', '0', '1']], 'actions': {'move': [['2', '1', '0', '0'], ['1', '0', '1', '0'], ['0', '0', '1', '0'], ['0', '0', '0', '2']], 'expose': [['0', '0', '0', '1'], ['0', '1', '0', '0'], ['0', '0', '1', '0'], ['1', '0', '0', '0']]}, 'queries': {'task': ['1', '0', '0', '0']}, 'closure_ranks': [1, 3, 4], 'condition': 'R A_a = reduced_A_a R for each declared action', 'metric': 'declared Euclidean coefficient metric; not a recovered physical metric'}, 'coordinates': ['3', '-2', '7', '5'], 'contract_digest': '8497dcc1b2a9bac988b9b00835374ad4e8e40563f8379bdeb752eed3081adb27'}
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
