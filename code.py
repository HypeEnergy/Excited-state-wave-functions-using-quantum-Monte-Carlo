import numpy as np
import matplotlib

rng = np.random.default_rng(6767676767)

def potential(x):
    k=40, a3 = 1, a4 = 1
    return 0.5*k*x**2 # 1D Harmonic Ocisllator
    #return -0.5*k*x**2 + a3*x**3 + a4*x**4 # 1D double-well oscillator

