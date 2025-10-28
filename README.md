# 🔬 Proyecto: Benchmark Riguroso de Multiplicación de Matrices ($N \times N$)
---
## 1. Objetivo General
**Evaluar de forma comparativa el rendimiento** del algoritmo de multiplicación de matrices cuadradas ($N \times N$) implementado en **C++, Go, Java, y Python**. El foco central es asegurar la **reproducibilidad** y **replicabilidad** de los resultados a través de la documentación de buenas prácticas, control estricto del entorno de ejecución, diseño de *pipelines* de experimentación y un riguroso análisis estadístico.

---
## 2. Hipótesis Científica
Las hipótesis buscan discernir el impacto del paradigma de ejecución (compilado nativo vs. VM/interpretado) en la eficiencia computacional.

* $\mathbf{H_0}$ **(Nula):** **No existe** una diferencia estadísticamente **significativa** entre los lenguajes en el **tiempo de ejecución** de la multiplicación de matrices $N \times N$.

* $\mathbf{H_1}$ **(Alternativa):** **Sí existen** diferencias estadísticamente **significativas**, y se espera que los lenguajes **compilados** (**C++, Go**) demuestren un **mejor rendimiento** (menor tiempo) que los lenguajes ejecutados en Máquina Virtual o **interpretados** (**Java, Python**).

---
## 3. Metodología Experimental

### 3.1 Implementación del Algoritmo
* **Algoritmo:** Implementar el algoritmo ***naive* $O(N^3)$** (basado en el clásico triple bucle anidado) en los cuatro lenguajes.
* **Generación de Matrices:**
    * Utilizar matrices generadas con **números enteros aleatorios**.
    * **Fijar una semilla común** (e.g., $\mathbf{42}$) en todas las implementaciones para garantizar la **consistencia** de las matrices de entrada y la **reproducibilidad** de los resultados.

---
### 3.2 Diseño Experimental
* **Valores de $N$ (Tamaño de Matriz): 2000**
    * $N \in \{ \mathbf{500}, \mathbf{1000}, \mathbf{2000} \}$.
* **Repeticiones: 10**
    * Realizar **al menos $\mathbf{5}$ ejecuciones** por cada configuración (Lenguaje $\times N$).
* **Variables Dependientes:**
    * **Tiempo de Ejecución** (medido en segundos, con la mayor precisión posible).

---
### 3.3 Recolección de Datos
* **Almacenamiento:** Guardar todas las métricas de rendimiento en el archivo:
    * `results/benchmark.csv`.
* **Documentación FAIR:** Elaborar un **mini *datasheet*** del conjunto de datos que documente:
    * Qué representan los datos.
    * Cómo fueron generados (versiones de lenguajes, *hardware*, semilla).
    * Limitaciones del *benchmark*.

---
### 3.4 Análisis Estadístico
* **Prueba Principal:** Aplicar un **Análisis de Varianza (ANOVA)** de un factor (**Lenguaje**) para determinar si existe alguna diferencia global en los tiempos medios.
* **Análisis Post-Hoc:** Si el valor **$p < 0.05$** (umbral de significancia), aplicar la prueba **Tukey HSD (Honestly Significant Difference)** para realizar comparaciones por pares de lenguajes e identificar las diferencias específicas.
* **Reporte Visual:** Presentar los resultados en:
    * **Tablas** que incluyan promedios y desviaciones.
    * **Gráficos** que muestren los promedios junto con sus **Intervalos de Confianza** (IC del 95%).

## ⚠️ Anotaciones y Posibles Desafíos del Proyecto

---

### 1. Limitaciones en el Dominio Estadístico

El investigador presenta una **limitación de conocimiento** en el dominio de la inferencia estadística necesaria para la fase de análisis.

* **Riesgo:** Inaplicación o malinterpretación de los tests estadísticos seleccionados (**ANOVA** y **Tukey HSD**).
* **Impacto:** Los resultados y las conclusiones sobre la **significancia de las diferencias** entre lenguajes podrían ser inválidas o no rigurosas.
* **Mitigación Sugerida:** Asignar tiempo para la **formación específica** en el uso práctico (mediante *scripts* en R/Python) y la correcta interpretación de estos análisis multivariables.

---

### 2. Curva de Aprendizaje y Complejidad de Entorno

La propuesta de usar **Docker** para garantizar la **replicabilidad** y el **control del entorno** (versiones, dependencias) introduce una complejidad inicial.

* **Desafío:** Supone una **curva de aprendizaje** y un **tiempo extra** considerable para la profundización en el uso de contenedores.
* **Impacto:** Retraso en el inicio de la fase de experimentación y *troubleshooting* adicional si las configuraciones de *networking* o recursos de Docker son incorrectas.
* **Beneficio Clave:** Aunque exige tiempo, el uso de Docker es **esencial** para cumplir con el **Objetivo General** de **reproducibilidad** y **replicabilidad** del *benchmark*.

Igualmente, se evaluaran posibles, aunque aun sin analizar, alternativas a docker.

## 4. Flujo de Ejecución y Replicabilidad (Reproducción)

Para garantizar que cualquier investigador pueda reproducir los resultados, se utiliza un contenedor **Docker** que unifica el entorno de ejecución.

### 4.1 Requisitos de Entorno

Antes de ejecutar cualquier comando, asegúrese de cumplir estos requisitos:

1. **Docker Engine:** Instalado y en ejecución. (Para Windows, esto significa tener **Docker Desktop**).

2. **Imagen del Benchmark:** La imagen de Docker debe estar construida y etiquetada como `exp-comp-docker-app:latest`.

3. **Directorio de Salida:** Crear un directorio local para recibir los resultados: `mkdir -p output` (ejecutar una vez).

| Sistema Operativo | Aplicación de Terminal Requerida | Herramienta Docker Necesaria | 
 | ----- | ----- | ----- | 
| **Linux** / macOS | Bash / Zsh | Docker Engine | 
| **Windows** | PowerShell | Docker Desktop | 
| **Windows** | Command Prompt (CMD) | Docker Desktop | 

### 4.2 Pipeline Unificado de Ejecución

El siguiente comando ejecuta el *pipeline* completo dentro del contenedor: **Generación de datos** $\rightarrow$ **Combinación** $\rightarrow$ **Análisis estadístico** $\rightarrow$ **Archivado de resultados**. La única diferencia por OS es la sintaxis de la ruta absoluta para el montaje del volumen (`-v`).

#### 4.2.1 Linux y macOS (Terminal: Bash / Zsh)

Utilice la sintaxis `$(pwd)` para obtener la ruta absoluta del directorio actual.

    docker run --rm \
    -v "$(pwd)/output":/app/results \
    exp-comp-docker-app:latest \
    bash -c " \
        # 1. GENERATE RAW DATA
        ./run_all.sh && \
        
        # 2. COMBINE DATA (Make sure you revert the chmod line here!)
        ./Report.sh && \
        
        # 3. ANALYZE AND ARCHIVE (Sourcing the script content)
        source analyze_and_archive.sh
    "

#### 4.2.2 Windows (Terminal: PowerShell)

Utilice `$$($pwd.path)` para obtener la ruta absoluta del directorio actual. La sintaxis de backtick (\`) se utiliza para la continuación de líneas en PowerShell.

    docker run --rm -v "$($pwd.path)/output:/app/results" exp-comp-docker-app:latest ` bash -c "

    # 1. GENERACIÓN DE DATOS ./run_all.sh && \

    # 2. COMBINACIÓN DE DATOS
    ./Report.sh && \
    
    # 3. ANÁLISIS, DISPLAY Y ARCHIVADO
    source analyze_and_archive.sh
    "

#### 4.2.3 Windows (Terminal: Command Prompt / CMD)

Utilice `%cd%` para obtener la ruta del directorio actual. El carácter `^` se utiliza para la continuación de líneas en CMD.

    docker run --rm ^ -v "%cd%/output":/app/results ^ exp-comp-docker-app:latest ^ bash -c "

    # 1. GENERACIÓN DE DATOS ./run_all.sh && \

    # 2. COMBINACIÓN DE DATOS
    ./Report.sh && \
    
    # 3. ANÁLISIS, DISPLAY Y ARCHIVADO
    source analyze_and_archive.sh
    "

**Nota Importante:** Tras la ejecución, el archivo comprimido **`analysis_results.tar.gz`** estará disponible en el directorio local `./output/`. El reporte estadístico principal también se imprimirá en la consola.

## 5. Reproducción Local (Sin Docker)

Para desarrolladores o investigadores que prefieren ejecutar los *scripts* directamente en su sistema operativo anfitrión, esta sección detalla el proceso para replicar el *pipeline* de análisis de datos usando las herramientas nativas.

### 5.1 Requisitos de Software Local

Asegúrese de tener instalados y accesibles desde la terminal los siguientes componentes:

1. **Compiladores y Runtimes de Lenguaje:** Para poder ejecutar los scripts del benchmark simulado (aún si usan mock data), debe tener:

   * **C++:** Compilador (e.g., GCC/G++).

   * **Go:** Go Runtime/Compiler.

   * **Java:** Java Development Kit (JDK 11+).

2. **Python 3.x**

3. **Bash** (o PowerShell con soporte Bash, como WSL o Git Bash en Windows).

4. **Dependencias Python:** Instale las librerías necesarias (Snakemake, NumPy, Pandas, etc.):

    pip install snakemake numpy pandas statsmodels seaborn matplotlib

### 5.2 Pasos de Ejecución Local

Asuma que todos los archivos (`run_all.sh`, `report_script.sh`, `Snakefile`, `config.yaml`, `analysis_script.py`, etc.) se encuentran en el directorio raíz de su proyecto.

1. **Generar el Directorio de Salida:**

        mkdir -p output

2. **Paso 1: Ejecución del Benchmark (Datos Mock)**
(Este paso simula la ejecución real de C++/Go/Java/Python, creando archivos CSV individuales)

        bash run_all.sh


3. **Paso 2: Combinación de Resultados (Merge CSV)**
(Ejecuta el script Bash para crear el archivo `combined_data_with_sources.csv` usado por Snakemake)

        bash Report.sh


4. **Paso 3: Ejecución del Análisis Estadístico (Snakemake)**
(Snakemake orquesta la ejecución de `analysis_script.py` para generar el reporte final en `results/final_stats_report.txt`)

        snakemake --snakefile Snakefile

Tras estos pasos, el reporte estadístico final (`results/final_stats_report.txt`) estará disponible en la ubicación definida por el archivo `config.yaml`.