# Contador Geiger-Müller: estadística de recuento y semivida

*[English below](#english)*

Análisis del recuento de fondo: agrupa las cuentas en intervalos, compara la varianza con la media y dibuja el histograma frente a la distribución de Poisson.

| Archivo | Para qué |
|---|---|
| `analisis_fondo.m` | Lee `fondo.csv` (una columna con las cuentas de cada segundo) y hace el análisis. Es el código del guion. |
| `en/background_analysis.m` | La misma versión con los comentarios en inglés. |

**Programas necesarios**
- MATLAB R2019a o posterior (usa `readmatrix`). No necesita toolboxes. También puede hacerse en Python.
- El programa del fabricante del contador GQ GMC-320 Plus para descargar los datos al ordenador (GQ Electronics).

**Cómo se usa:** exporte las cuentas por segundo del contador a un archivo `fondo.csv`, póngalo en la misma carpeta que el código y ejecute `analisis_fondo`.

**Descargar:** botón verde «Code» → «Download ZIP». Descomprima la carpeta y ábrala en MATLAB como carpeta de trabajo.

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
## English: Geiger-Müller Counter: Counting Statistics and Half-Life

Analysis of the background count: it groups the counts into intervals, compares the variance with the mean and plots the histogram against the Poisson distribution.

| File | Purpose |
|---|---|
| `en/background_analysis.m` | Reads `fondo.csv` (one column with the counts in each second) and performs the analysis. This is the code in the lab script. |
| `analisis_fondo.m` | Spanish version. |

**Required software**
- MATLAB R2019a or later (it uses `readmatrix`). No toolboxes needed. It can also be done in Python.
- The manufacturer's software for the GQ GMC-320 Plus counter, to download the data to the computer (GQ Electronics).

**How to use it:** export the counts per second from the counter to a file `fondo.csv`, put it in the same folder as the code and run `background_analysis`.

**Download:** green “Code” button → “Download ZIP”. Unzip the folder and open it in MATLAB as the working folder.

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.
