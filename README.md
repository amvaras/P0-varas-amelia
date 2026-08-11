# P0-varas-amelia

Proyecto 0 del curso Métodos Computacionales en Obras Civiles.

## Descripción

Este proyecto tiene como propósito implementar un benchmark de multiplicación de matrices (`mimatmul`) en Python puro y comparar su desempeño con implementaciones optimizadas (como las de NumPy y/o BLAS). Los resultados se guardarán en `data/` y las figuras en `figures/`.

## Sistema operativo

Windows 11

## Versión de Python

3.11.2

## Instalación

### 1. Clonar el repositorio

```bash
git clone <URL_del_repositorio>
cd P0-varas-amelia
```

### 2. Crear el ambiente virtual

```bash
python -m venv .venv
```

### 3. Activar el ambiente virtual en Windows (Git Bash)

```bash
source .venv/Scripts/activate
```

### 4. Instalar las dependencias

```bash
pip install -r requirements.txt
```

## Ejecución

```bash
# Correr las pruebas automáticas
pytest

# Guardar la información del computador en data/system_info.json
python src/system_info.py

# Ejecutar el benchmark y generar data/benchmark_results.csv y figures/benchmark.png
python src/benchmark.py
```

## Información del computador

Obtenida con `python src/system_info.py`:

| Campo                    | Valor                                           |
| ------------------------ | ----------------------------------------------- |
| Sistema operativo        | Windows                                         |
| Arquitectura             | AMD64                                           |
| Versión de Python        | 3.11.2                                          |
| Versión de NumPy         | 2.4.6                                           |
| Procesador               | Intel64 Family 6 Model 142 Stepping 12, GenuineIntel |
| Núcleos físicos          | 2                                               |
| Procesadores lógicos     | 4                                               |
| RAM total                | 4 110 012 416 bytes (≈ 3.8 GB)                  |

## Benchmark

`src/benchmark.py` genera matrices cuadradas `float64` de tamaños 25, 50, 75 y 100 (seguros para este computador) y mide, con `time.perf_counter()`, el tiempo de multiplicación de `mimatmul` (ciclos explícitos de Python) frente a NumPy (`A @ B`). Hace una ejecución de calentamiento y tres repeticiones por tamaño y método, y guarda todas las mediciones reales en CSV.

## Resultados

Los resultados se guardan en:

- `data/benchmark_results.csv`: una fila por medición con `metodo`, `tamano`, `repeticion` y `tiempo`.
- `figures/benchmark.png`: gráfico del tiempo de ejecución vs. tamaño de matriz, con una curva para `mimatmul` y otra para NumPy.

## Observaciones de rendimiento

1. **¿`mimatmul` parece utilizar uno o varios núcleos?** Uno solo. Es Python puro con ciclos `for` que se ejecutan en un único hilo.
2. **¿NumPy parece utilizar uno o varios núcleos?** Puede aprovechar varios núcleos a través de la librería BLAS subyacente, aunque en matrices tan pequeñas el tiempo de cómputo es mínimo y se aprecia poco.
3. **¿Por qué NumPy es más rápido?** Sus bucles están escritos en código compilado (C/Fortran, BLAS) con optimizaciones como vectorización y mejor uso de la caché, mientras que `mimatmul` interpreta cada operación elemento por elemento en Python.
4. **¿Por qué las repeticiones cambian ligeramente?** Por procesos del sistema operativo en segundo plano, la variación de frecuencia del CPU y el estado de la caché; por eso se mide más de una vez y se reportan tiempos mínimos.
5. **¿Cuál es aproximadamente la matriz cuadrada más grande que cabría en la RAM libre del computador?** Con ~3.8 GB de RAM total y suponiendo ~2 GB libres, una matriz `float64` de n×n ocupa 8·n² bytes; considerando A, B y el resultado (24 bytes por elemento), cabría una de aproximadamente n ≈ 9000.

## Uso de OpenCode

- **Qué hizo correctamente:** implementó `mimatmul`, las pruebas automáticas y el benchmark; ejecutó pytest y regeneró los CSV y la figura.
- **Qué hubo que corregir:** los primeros tests usaban `pytest.approx` con listas anidadas, que no está soportado, y se corrigieron usando `np.allclose`.
- **Qué archivo comprendí mejor:** `src/mimatmul.py`, por ser corto y tener el algoritmo de multiplicación explícito.
- **Qué parte todavía me resulta menos clara:** por qué las repeticiones del benchmark varían tanto entre ejecuciones y qué optimizaciones internas de BLAS se activan en cada caso.

## Estado actual

El proyecto corresponde a la entrega **P0E2**. En esta etapa se implementaron `mimatmul`, sus pruebas, el benchmark (`src/benchmark.py`), los resultados (`data/benchmark_results.csv`) y la figura (`figures/benchmark.png`).
