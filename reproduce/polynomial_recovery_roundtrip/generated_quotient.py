from fractions import Fraction

def evaluate(d0, y0, y1):
    if type(d0) not in (int, Fraction):
        raise TypeError('inputs must be exact int or Fraction')
    d0 = Fraction(d0)
    if type(y0) not in (int, Fraction):
        raise TypeError('inputs must be exact int or Fraction')
    y0 = Fraction(y0)
    if type(y1) not in (int, Fraction):
        raise TypeError('inputs must be exact int or Fraction')
    y1 = Fraction(y1)
    return ((Fraction(-3, 1) * y0) + (Fraction(-2, 1) * d0) + (Fraction(4, 1) * y1))
