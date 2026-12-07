import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(67)

def potential(x):
    k, a3, a4 = 1, 1, 1
    #return 0.5*k*x**2 # 1D Harmonic Ocisllator
    return -0.5*k*x**2 + a3*x**3 + a4*x**4 # 1D double-well oscillator

'''
Place N_0 walkers at initial set of positions Xi

computer reference energy: Vref = Sum( V(xi)/N_0  )

numberOfBins - number of points ove

x[]     positions of walkers
phi0[]   estimate of ground state wave function
xv[]     x values for computing phi0
N0      desired number of walkers
N       actual number of walkers
ds      step size
dt      time interval
vavg    mean potential
vref    reference potential
eAccum
xmin    minimum x
mcs     Num of mcs run  (I THINK)
'''

numberOfBins = 10000
ds = 0.05

N = 1000
N0 = N
x = np.zeros(2*numberOfBins)
phi0 = np.zeros(numberOfBins)
xv = np.zeros(numberOfBins)
xmin = -ds*numberOfBins/2.0
'''
binEdge = xmin
for i in range(numberOfBins):
    xv[i] = binEdge
    binEdge += ds
''' # this line replaces the loop entirely
xv = np.arange(numberOfBins) * ds + xmin
vref = 0
initialWidth = 1
for i in range(N):
    x[i] = (2*rng.random() - 1)*initialWidth
    vref += potential(x[i])
vref = vref/N0
vavg = 0
eAccum = 0
mcs = 0
dt = ds**2

def monteCarloWalk(N, ds, vref, x, dt, N0):
    vsum = 0
    for i in range(N-1, -1, -1):
        if rng.random() < 0.5:
            x[i] += ds
        else:
            x[i] -= ds

        pot = potential(x[i])
        dv = pot - vref
        vsum += pot

        if dv < 0:
            if(N==0 or rng.random()< -dv*dt) and (N<x.size):
                x[N] = x[i]
                vsum += pot
                N += 1
        else:
            if(rng.random() < dv*dt) and (N>0):
                N -= 1
                x[i] = x[N]
                vsum -= pot

    if N==0:
        vavg = 0
    else:
        vavg = vsum/N
    vref = vavg -(N-N0)/N0/dt

    return N, vref, vavg

def doMCS(N, ds, vref, x, dt, vavg, N0, phi0, eAccum):
    N, vref, vavg = monteCarloWalk(N, ds, vref, x, dt, N0)
    eAccum += vavg
    for i in range(N):
        b = int((x[i] - xmin) / ds)
        if (b>=0) and (b<numberOfBins):
            phi0[b]+=1
    return N, vref, vavg, eAccum


#Actually running the code

count=1000
while count>0:
    N, vref, vavg = monteCarloWalk(N, ds, vref, x, dt, N0)
    count-=1

count = 5000
while count>0:
    N, vref, vavg, eAccum = doMCS(N, ds, vref, x, dt, vavg, N0, phi0, eAccum)
    mcs+=1
    count -=1

phi0 = phi0 / np.sqrt(np.sum(phi0**2) * ds)

print("energy = " + str(eAccum/mcs))

xc = xv + ds/2                                    # bin centers
#exact = (1/np.pi)**0.25 * np.exp(-xc**2 / 2)
#curve = -0.5*xc**2 + xc**3 + xc**4

#plt.plot(xc, curve, label="Exact")
plt.plot(xc, phi0, label="QMC", color='red')
plt.legend()
plt.xlim(-5, 5)
plt.xlabel("x")
plt.ylabel("phi0(x)")
plt.show()