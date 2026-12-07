# Contador Geiger-Müller: estadística de recuento y semivida

*[English below](#english)*

Análisis del recuento de fondo: agrupa las cuentas en intervalos, compara la varianza con la media y dibuja el histograma frente a la distribución de Poisson. Se puede trabajar en **MATLAB** o en **Python**.

**Datos de ejemplo:** `fondo_ejemplo.csv` son 600 s de recuento **simulado** (0,45 cuentas por segundo), para probar el código antes de la práctica. Para descargar sus datos del contador GQ GMC-320 Plus se usa el programa del fabricante (GQ Electronics).

**Descargar:** botón verde «Code» → «Download ZIP» y descomprima la carpeta.

## Opción 1: MATLAB

| Archivo | Para qué |
|---|---|
| `analisis_fondo.m` | Lee `fondo.csv` (una columna con las cuentas de cada segundo) y hace el análisis. Es el código del guion. |
| `en/background_analysis.m` | La misma versión con los comentarios en inglés. |

**Necesita:** MATLAB R2019a o posterior (usa `readmatrix`), sin toolboxes. Para probarlo antes de la práctica, copie `fondo_ejemplo.csv` con el nombre `fondo.csv`.

## Opción 2: Python (sin MATLAB)

| Archivo | Para qué |
|---|---|
| `python/analisis_fondo.py` y `.ipynb` | El mismo análisis. Buscan `fondo.csv` en la carpeta `python/` o en la raíz del repositorio; si no está, usan `fondo_ejemplo.csv`. |
| `python/en/` | Las mismas versiones con los comentarios en inglés. |

**Librerías** (`python/requirements.txt`): numpy, scipy, matplotlib y jupyter.

**Instalación (una vez):**
1. Instale Python 3.9 o posterior. Lo más sencillo es [Anaconda](https://www.anaconda.com/download), que ya trae casi todo; también vale Python de [python.org](https://www.python.org/downloads/).
2. Abra una terminal (en Windows, *Anaconda Prompt*), entre en la carpeta `python/` del repositorio e instale las librerías:
   ```
   pip install -r requirements.txt
   ```

**Uso:** los archivos `.py` se ejecutan con `python archivo.py` desde la carpeta `python/`. Los cuadernos `.ipynb` se abren con Jupyter (`jupyter notebook` o `jupyter lab` en la carpeta `python/`), con VS Code o subiéndolos a Google Colab; se ejecutan celda a celda (Mayús + Intro).

---

Física Experimental III · Grado en Física · Universidad de Castilla-La Mancha (Toledo). El guion completo de la práctica está en el Campus Virtual.

<a id="english"></a>
# English: Geiger-Müller Counter: Counting Statistics and Half-Life

Analysis of the background count: it groups the counts into intervals, compares the variance with the mean and plots the histogram against the Poisson distribution. You can work in **MATLAB** or in **Python**.

**Sample data:** `fondo_ejemplo.csv` holds 600 s of **simulated** counts (0.45 counts per second), to try the code before the lab session. The manufacturer's software (GQ Electronics) is used to download your data from the GQ GMC-320 Plus counter.

**Download:** green “Code” button → “Download ZIP” and unzip the folder.

## Option 1: MATLAB

| File | Purpose |
|---|---|
| `en/background_analysis.m` | Reads `fondo.csv` (one column with the counts in each second) and performs the analysis. This is the code in the lab script. |
| `analisis_fondo.m` | Spanish version. |

**Requires:** MATLAB R2019a or later (it uses `readmatrix`), no toolboxes. To try it before the lab session, copy `fondo_ejemplo.csv` as `fondo.csv`.

## Option 2: Python (without MATLAB)

| File | Purpose |
|---|---|
| `python/en/background_analysis.py` and `.ipynb` | The same analysis. They look for `fondo.csv` in the `python/` folder or in the root of the repository; if it is not there, they use `fondo_ejemplo.csv`. |
| `python/` | Spanish versions. |

**Libraries** (`python/requirements.txt`): numpy, scipy, matplotlib and jupyter.

**Installation (once):**
1. Install Python 3.9 or later. The easiest option is [Anaconda](https://www.anaconda.com/download), which already includes almost everything; Python from [python.org](https://www.python.org/downloads/) also works.
2. Open a terminal (on Windows, *Anaconda Prompt*), go into the `python/` folder of the repository and install the libraries:
   ```
   pip install -r requirements.txt
   ```

**Usage:** the `.py` files run with `python file.py` from the `python/` folder. The `.ipynb` notebooks open with Jupyter (`jupyter notebook` or `jupyter lab` in the `python/` folder), with VS Code or by uploading them to Google Colab; run them cell by cell (Shift + Enter).

---

Experimental Physics III · BSc in Physics · University of Castilla-La Mancha (Toledo). The full lab script is on the Virtual Campus.
