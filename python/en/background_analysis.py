# Analysis of the background count with the Geiger-Muller counter
# Python version of background_analysis.m
# Requires: numpy, scipy, matplotlib
import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

# Data: one column with the counts in each second
# Looks for fondo.csv (your data) and, if missing, the simulated data
fichero = None
for nombre in ['fondo.csv', 'fondo_ejemplo.csv']:
    for carpeta in ['.', '..', os.path.join('..', 'datos'),
                    os.path.join('..', '..'),
                    os.path.join('..', '..', 'datos')]:
        ruta = os.path.join(carpeta, nombre)
        if fichero is None and os.path.exists(ruta):
            fichero = ruta
print('Data:', fichero)
c = np.genfromtxt(fichero, delimiter=',')
c = c[~np.isnan(c)]                    # drop headers

dt = 10                                # interval width (s)
M = len(c) // dt                       # number of intervals
n = c[:M*dt].reshape(M, dt).sum(axis=1)

mu = n.mean()
s2 = n.var(ddof=1)
print(f'mean = {mu:.2f}, variance = {s2:.2f}')
print(f'variance/mean = {s2/mu:.2f}')

k = np.arange(0, int(n.max()) + 1)
P = poisson.pmf(k, mu)                 # Poisson
plt.hist(n, bins=np.arange(-0.5, n.max() + 1.5),
         density=True, label='measured')
plt.plot(k, P, 'o-', label='Poisson')
plt.xlabel('counts per interval')
plt.ylabel('relative frequency')
plt.legend()
plt.show()
