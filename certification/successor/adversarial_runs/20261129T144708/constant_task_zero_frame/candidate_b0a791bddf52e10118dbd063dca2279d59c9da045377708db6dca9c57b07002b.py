from fractions import Fraction
DATA = {'frame': {'dimension': 3, 'rank': 0, 'hidden_dimension': 3, 'frame': [], 'projector': [['0', '0', '0'], ['0', '0', '0'], ['0', '0', '0']], 'actions': {'a': []}, 'queries': {'task': []}, 'closure_ranks': [0], 'condition': 'R A_a = reduced_A_a R for each declared action', 'metric': 'declared Euclidean coefficient metric; not a recovered physical metric'}, 'coordinates': [], 'contract_digest': '1e5e1ecc4ed32d00407d89157d416aacdf0ca19345a5c5b8ba45f613e0effbc8'}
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
