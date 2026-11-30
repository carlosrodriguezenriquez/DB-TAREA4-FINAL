# ANALISIS EXPLORATORIO Y DB INTERACTIVO (IBM HR Analytics)

[![Streamlit App](https://streamlit.io)](https://db-tarea4-final-iusbhdccg8obar8xy3eoj.streamlit.app)

## LINK DB PUBLICADO
**Aplicación** [https://db-tarea4-final-iusbhdccg8obar8xy3eoj.streamlit.app](https://db-tarea4-final-iusbhdccg8obar8xy3eoj.streamlit.app)

## DESCRIPCIÓN DEL PROYECTO
Desarrollo y despliegue de un tablero interactivo de Análisis Exploratorio de Datos (EDA) construido en **Python** con **Streamlit**, diseñado para explorar los factores organizacionales, salariales y laborales que influyen en la rotación de personal (*Attrition*) dentro de una empresa.

Para el análisis se utilizó el conjunto de datos **IBM HR Analytics Employee Attrition & Performance** (publicado por IBM Data Scientists en Kaggle), el cual contiene **1,470 registros** y **35 variables** relacionadas con el perfil demográfico, departamento, cargo, ingresos mensuales, realización de horas extra y antigüedad de los colaboradores.

La elección de este dataset responde a su relevancia en la gestión empresarial y el talento humano: permite transformar datos operativos en información visual clara para que tanto perfiles técnicos como directivos puedan identificar focos de fuga de talento, validar diferencias salariales mediante pruebas estadísticas y tomar decisiones preventivas basadas en evidencia.

## HALLAZGOS PRINCIPALES

* **Tasa general de rotación:** El **16.1%** de los empleados registrados (237 de 1,470) dejó la organización, concentrándose principalmente en los niveles operativos y cargos iniciales.
* **Brecha salarial significativa:** Existe una diferencia marcada entre los ingresos de quienes permanecen en la empresa (promedio de **\$6,832.39 USD**) y quienes renuncian (promedio de **\$4,787.09 USD**), confirmada mediante una prueba *t* de Welch (p < 0.05).
* **Alto impacto de las horas extra:** Entre los colaboradores que realizan horas extra (*OverTime = Yes*), la tasa de renuncia asciende al **30.5%**, casi triplicando la tasa de quienes mantienen una jornada regular (**10.4%**).

## Instrucciones de Instalación y Ejecución Local

1. **CLONACIÓN REPOSITORIO:**
   ```bash
   git clone https://github.com
   cd DB-TAREA4-FINAL
   ```

2. **INSTALACIÓN DEPENDENCIAS REQUERIDAS:**
   ```bash
   pip install -r requirements.txt
   ```
   *(En Windows, si `pip` no está en el PATH, ejecuta: `py -m pip install -r requirements.txt`)*.

3. **EJECUTAR APLICACIÓN Streamlit:**
   ```bash
   streamlit run app.py
   ```
   *(O en Windows: `py -m streamlit run app.py`)*.

4. **APERTURA DE NAVEGADOR:**
   La aplicación se abrirá automáticamente en `http://localhost:8501`.

