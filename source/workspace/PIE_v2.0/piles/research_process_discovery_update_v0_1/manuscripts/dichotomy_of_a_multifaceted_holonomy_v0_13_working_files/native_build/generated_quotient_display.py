from fractions import Fraction
DATA = {'frame': {'dimension': 4,
           'rank': 3,
           'hidden_dimension': 1,
           'frame': [['1', '0', '0', '0'], ['0', '1', '0', '0'],
                     ['0', '0', '1', '0']],
           'projector': [['1', '0', '0', '0'], ['0', '1', '0', '0'],
                         ['0', '0', '1', '0'], ['0', '0', '0', '0']],
           'actions': {'move': [['2', '1', '0'], ['1', '0', '1'], ['0', '0', '1']]},
           'queries': {'task': ['1', '0', '0']},
           'closure_ranks': [1, 2, 3],
           'condition': 'R A_a = reduced_A_a R for each declared action',
           'metric': 'declared Euclidean coefficient metric; not a recovered '
                     'physical metric'},
 'coordinates': ['3', '-2', '7'],
 'contract_digest': '399ea03933e2e28000c698ab8bde43b526ebe26926003ca24d5e0f8003c118a3'}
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
