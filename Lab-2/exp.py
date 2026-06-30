import math
import random

def prob_expo(e, t):
    e = float(e)
    t = float(t)
    return math.exp(-e/t)

def prob_normal(e, t):
    e = float(e)
    t = float(t)

    return (1/(math.sqrt(2*math.pi))) * math.exp(-math.pow(e/t, 2)/2)


f = prob_expo
g = prob_expo
