from fractions import Fraction
DATA = {'frame': {'dimension': 3, 'rank': 3, 'hidden_dimension': 0, 'frame': [['1', '0', '0'], ['0', '1', '0'], ['0', '0', '1']], 'projector': [['1', '0', '0'], ['0', '1', '0'], ['0', '0', '1']], 'actions': {'a': [['2/3', '1', '0'], ['0', '2', '1'], ['1', '0', '4']], 'b': [['1/2', '0', '0'], ['-1/2', '1/2', '0'], ['1/2', '-1/2', '1/2']]}, 'queries': {'task': ['1/5', '-2/5', '3/5']}, 'closure_ranks': [1, 3], 'condition': 'R A_a = reduced_A_a R for each declared action', 'metric': 'declared Euclidean coefficient metric; not a recovered physical metric'}, 'coordinates': ['2/7', '0', '0'], 'contract_digest': 'e0f0768d1c3b8e8d09c6fdcebf04cd8431586b4d8dab4cd925629e274d7dc4bb'}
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
