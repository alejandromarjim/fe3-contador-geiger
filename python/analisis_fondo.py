# Analisis del recuento de fondo con el contador Geiger-Muller
# Version en Python de analisis_fondo.m
# Necesita: numpy, scipy, matplotlib
import os
import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import poisson

# Datos: una columna con las cuentas de cada segundo
# Busca fondo.csv (sus datos) y, si no esta, los datos simulados
fichero = None
for nombre in ['fondo.csv', 'fondo_ejemplo.csv']:
    for carpeta in ['.', '..', os.path.join('..', 'datos'),
                    os.path.join('..', '..'),
                    os.path.join('..', '..', 'datos')]:
        ruta = os.path.join(carpeta, nombre)
        if fichero is None and os.path.exists(ruta):
            fichero = ruta
print('Datos:', fichero)
c = np.genfromtxt(fichero, delimiter=',')
c = c[~np.isnan(c)]                    # quita cabeceras

dt = 10                                # anchura del intervalo (s)
M = len(c) // dt                       # numero de intervalos
n = c[:M*dt].reshape(M, dt).sum(axis=1)

mu = n.mean()
s2 = n.var(ddof=1)
print(f'media = {mu:.2f}, varianza = {s2:.2f}')
print(f'varianza/media = {s2/mu:.2f}')

k = np.arange(0, int(n.max()) + 1)
P = poisson.pmf(k, mu)                 # Poisson
plt.hist(n, bins=np.arange(-0.5, n.max() + 1.5),
         density=True, label='medidas')
plt.plot(k, P, 'o-', label='Poisson')
plt.xlabel('cuentas por intervalo')
plt.ylabel('frecuencia relativa')
plt.legend()
plt.show()
