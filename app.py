import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

st.set_page_config(
    page_title='Dashboard EDA - IBM HR Analytics',
    page_icon='📊',
    layout='wide'
)

#ANÁLISIS ROTACIÓN EMPLEADOS
st.title('AnálisisRotación de Empleados (IBM HR Analytics)')
st.markdown('''
**Dataset:** *IBM HR Analytics Employee Attrition & Performance* | **Fuente:** IBM Data Scientists / Kaggle  
Este tablero interactivo permite explorar los factores asociados a la rotación de personal (*Attrition*), 
analizando la distribución salarial, la carga de horas extra y el perfil por departamento.
''')
st.divider()


@st.cache_data
def cargar_datos():
    # Asegúrate de que el archivo CSV esté en la misma carpeta que app.py
    # Si renombraste tu archivo, cambia el nombre aquí abajo:
    df = pd.read_csv('WA_Fn-UseC_-HR-Employee-Attrition.csv')
    return df

try:
    df = cargar_datos()
except FileNotFoundError:
    st.error("No se encontró archivo 'WA_Fn-UseC_-HR-Employee-Attrition.csv'. Ubícalo en la misma carpeta que app.py o actualiza nombre en código.")
    st.stop()

# ==============================================================================
# SIDEBAR
# ==============================================================================
with st.sidebar:
    st.header('Filtros Interactivos')
    st.markdown('Ajusta los controles para actualizar las métricas y gráficos en tiempo real:')
    
    # Filtro categórico (st.multiselect)
    departamentos = sorted(df['Department'].unique())
    dept_seleccionados = st.multiselect(
        'Departamento (Department):',
        options=departamentos,
        default=departamentos
    )
    
    # Filtro numérico (st.slider)
    min_salario = int(df['MonthlyIncome'].min())
    max_salario = int(df['MonthlyIncome'].max())
    rango_salario = st.slider(
        'Rango de Ingreso Mensual ($ USD):',
        min_value=min_salario,
        max_value=max_salario,
        value=(min_salario, max_salario),
        step=500
    )

# Aplicar filtros al DataFrame
df_filtrado = df[
    (df['Department'].isin(dept_seleccionados)) &
    (df['MonthlyIncome'] >= rango_salario[0]) &
    (df['MonthlyIncome'] <= rango_salario[1])
]

# Validación por si el usuario desmarca todos los departamentos
if df_filtrado.empty:
    st.warning("No hay registros que coincidan con filtros seleccionados. Seleccione un departamento o amplíe rango salarial.")
    st.stop()

# ==============================================================================
# SECCIÓN 1
# ==============================================================================
st.header('1. Exploración de Datos')

col1, col2, col3, col4 = st.columns(4)

conteo_registros = len(df_filtrado)
media_salario = df_filtrado['MonthlyIncome'].mean()
std_salario = df_filtrado['MonthlyIncome'].std()
tasa_rotacion = (df_filtrado['Attrition'] == 'Yes').mean() * 100

with col1:
    st.metric(label='Total de Empleados (Conteo)', value=f'{conteo_registros:,}')
with col2:
    st.metric(label='Ingreso Mensual Promedio (Media)', value=f'${media_salario:,.2f}')
with col3:
    st.metric(label='Desviación Estándar Salarial', value=f'${std_salario:,.2f}')
with col4:
    st.metric(label='Tasa de Rotación (Attrition)', value=f'{tasa_rotacion:.1f}%')

st.subheader('Tabla de Registros Filtrados')
columnas_mostrar = [
    'EmployeeNumber', 'Department', 'JobRole', 'JobLevel',
    'MonthlyIncome', 'OverTime', 'Age', 'TotalWorkingYears', 'Attrition'
]
st.dataframe(df_filtrado[columnas_mostrar], use_container_width=True, height=280)
st.divider()

# ==============================================================================
# SECCIÓN 2
# ==============================================================================
st.header('2. Visualizaciones Exploratorias')

fila1_col1, fila1_col2 = st.columns(2)

# Gráfico 1: Histograma + KDE de Ingreso Mensual
with fila1_col1:
    st.subheader('Distribución del Ingreso Mensual')
    fig1, ax1 = plt.subplots(figsize=(6, 4))
    sns.histplot(df_filtrado['MonthlyIncome'], kde=True, bins=25, color='#2b5c8f', ax=ax1)
    ax1.set_title('Distribución de Salarios (MonthlyIncome)')
    ax1.set_xlabel('Ingreso Mensual ($ USD)')
    ax1.set_ylabel('Cantidad de Empleados')
    st.pyplot(fig1)

# Gráfico 2: Boxplot de Ingreso Mensual vs Rotación
with fila1_col2:
    st.subheader('Brecha Salarial según Rotación')
    fig2, ax2 = plt.subplots(figsize=(6, 4))
    sns.boxplot(
        data=df_filtrado, x='Attrition', y='MonthlyIncome',
        palette={'No': '#4c9f70', 'Yes': '#d95f59'}, ax=ax2
    )
    ax2.set_title('Ingreso Mensual por Estado de Rotación')
    ax2.set_xlabel('¿Dejó la empresa? (Attrition)')
    ax2.set_ylabel('Ingreso Mensual ($ USD)')
    st.pyplot(fig2)

fila2_col1, fila2_col2 = st.columns(2)


with fila2_col1:
    st.subheader('Impacto de las Horas Extra en la Rotación')
    fig3, ax3 = plt.subplots(figsize=(6, 4))
    sns.countplot(
        data=df_filtrado, x='OverTime', hue='Attrition',
        palette={'No': '#4c9f70', 'Yes': '#d95f59'}, ax=ax3
    )
    ax3.set_title('Rotación según Realización de Horas Extra')
    ax3.set_xlabel('¿Realiza Horas Extra? (OverTime)')
    ax3.set_ylabel('Cantidad de Empleados')
    ax3.legend(title='Rotación')
    st.pyplot(fig3)


with fila2_col2:
    st.subheader('Correlación entre Variables Clave')
    vars_corr = ['Age', 'JobLevel', 'MonthlyIncome', 'TotalWorkingYears', 'YearsAtCompany']
    corr_matrix = df_filtrado[vars_corr].corr()
    fig4, ax4 = plt.subplots(figsize=(6, 4))
    sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='Blues', cbar=False, ax=ax4)
    ax4.set_title('Mapa de Calor de Correlaciones')
    st.pyplot(fig4)

st.divider()

# ==============================================================================
# SECCIÓN 3
# ==============================================================================
st.header('3. Validación Estadística')

# Cálculo dinámico de la prueba t entre empleados que se van vs los que se quedan
grupo_se_quedan = df_filtrado[df_filtrado['Attrition'] == 'No']['MonthlyIncome']
grupo_se_van = df_filtrado[df_filtrado['Attrition'] == 'Yes']['MonthlyIncome']

if len(grupo_se_quedan) > 1 and len(grupo_se_van) > 1:
    t_stat, p_val = stats.ttest_ind(grupo_se_quedan, grupo_se_van, equal_var=False)
    media_quedan = grupo_se_quedan.mean()
    media_van = grupo_se_van.mean()
    
    st.info(f'''
    **Prueba aplicada:** Comparación promedios salariales (Prueba T de Welch) entre empleados que permanecen en la empresa y quienes renuncian.
    
    * **Salario promedio de quienes permanecen:** ${media_quedan:,.2f} USD
    * **Salario promedio de quienes se van:** ${media_van:,.2f} USD
    * **Resultado estadístico:** t = {t_stat:.2f} | Valor p = {p_val:.4f}
    
    **¿Qué es esto?**  
    {"Diferencia salarial es real. En la práctica, trabajadores que abandonan la organización ganan en promedio significativamente menos que quienes se quedan, lo que confirma que la compensación económica está fuertemente ligada a la retención del talento." if p_val < 0.05 else "Con filtros seleccionados, no shay diferencia salarial entre quienes se van los que se quedan; en este segmento específico."}
    ''')
else:
    st.warning("Se requiere registros de empleados que continúan y empleados que rotan para realizar prueba comparativa.")

st.divider()

st.header('4. Informe: Claves en Rotación de Personal')

st.markdown('''
### ¿Qué analicé?
Se revisó la información laboral, salarial y demográfica de los colaboradores de la compañía, distribuidos en las áreas de Investigación-Desarrollo, Ventas-Recursos Humanos. El propósito fue entender la razon por la cual algunas personas deciden renunciar mientras continua en la organización, se evaluarn aspectos cotidianos como asignación salarial mensual, la frecuencia con la que trabajan en horas extra, la antigüedad en el cargo y el área donde trabajan.

### ¿Qué encontré?
Al observar el comportamiento del equipo se denotan 03 aspectos:
* **La fuga de talento se concentra en los sueldos más bajos:** de todo el personal, aproximadamente **16 de cada 100 empleados** han dejado la empresa. Quienes renuncian ganan, en promedio, cerca de **$4,787 USD al mes**, una cifra muy inferior al promedio de **$6,832 USD** que perciben quienes se quedan.
* **El trabajo en horas extra catapultan las renuncias:** Entre los colaboradores que trabajan jornadas adicionales, casi **1 de cada 3 termina renunciando (30.5%)**, mientras que en el grupo con horario regular las salidas apenas llegan a **1 de cada 10 (10.4%)**.
* **El área de Ventas presenta la mayor fuga de personal:** asi Investigación y Desarrollo es el área más grande, Ventas registra la proporción más alta de renuncias frente al tamaño de su equipo.

### ¿Qué significa?
Estos resultados muestran que la rotación no ocurre al azar ni afecta por igual a toda la empresa. El desgaste acumulado por jornadas extendidas, sumado a una remuneración baja en los cargos iniciales y operativos, está empujando a los colaboradores a buscar mejores oportunidades fuera de la organización. Perder personal en estas áreas implica asumir costos constantes de contratación, curvas de aprendizaje lentas y pérdida de continuidad comercial.

### ¿Qué se recomendaría?
La recomendación es que para frenar la salida de talento y mejorar la estabilidad de los equipos, se aplique tres acciones concretas:
1. **Revisar las asignaciones salariales de ingreso:** Ajustar la compensación y los esquemas de incentivos en los cargos operativos y en el equipo de Ventas para hacerlos más competitivos frente al mercado.
2. **Controlar las horas extra:** Establecer límites mensuales de jornadas adicionales y crear alertas tempranas para detectar sobrecarga laboral antes de que derive en renuncias.
3. **Crear rutas para el crecimiento temprano:** Diseñar planes de ascenso y reconocimiento durante los primeros dos años de antigüedad, que es la etapa donde los colaboradores son más vulnerables a dejar la empresa.
''')

# Dos visualizaciones ejecutivas en lenguaje no técnico (actualizables con filtros)
st.subheader('Resumen para Toma de Decisiones')
ejec_col1, ejec_col2 = st.columns(2)

with ejec_col1:
    fig_ej1, ax_ej1 = plt.subplots(figsize=(6, 4))
    tasa_ot = (
        df_filtrado.groupby('OverTime')['Attrition']
        .apply(lambda x: (x == 'Yes').mean() * 100)
        .reset_index()
    )
    tasa_ot['Jornada'] = tasa_ot['OverTime'].map({
        'No': 'Horario Regular',
        'Yes': 'Con Horas Extra'
    })
    sns.barplot(
        data=tasa_ot, x='Jornada', y='Attrition',
        palette=['#4c9f70', '#d95f59'], ax=ax_ej1
    )
    ax_ej1.set_title('% Empleados que Renuncian según su Jornada')
    ax_ej1.set_xlabel('Tipo Jornada Laboral')
    ax_ej1.set_ylabel('% Renuncias')
    ax_ej1.set_ylim(0, max(tasa_ot['Attrition'].max() + 8, 10))
    for i, v in enumerate(tasa_ot['Attrition']):
        ax_ej1.text(i, v + 1, f'{v:.1f}%', ha='center', fontweight='bold')
    st.pyplot(fig_ej1)

with ejec_col2:
    fig_ej2, ax_ej2 = plt.subplots(figsize=(6, 4))
    prom_sal = (
        df_filtrado.groupby('Attrition')['MonthlyIncome']
        .mean()
        .reset_index()
    )
    prom_sal['Estado'] = prom_sal['Attrition'].map({
        'No': 'Permanece en Empresa',
        'Yes': 'Renunció a la Empresa'
    })
    sns.barplot(
        data=prom_sal, x='Estado', y='MonthlyIncome',
        palette=['#2b5c8f', '#e08e45'], ax=ax_ej2
    )
    ax_ej2.set_title('Sueldo Mensual Promedio: Quienes se Quedan vs. Quienes se Van')
    ax_ej2.set_xlabel('Situación del trabajador')
    ax_ej2.set_ylabel('Sueldo Mensual Promedio ($ USD)')
    ax_ej2.set_ylim(0, prom_sal['MonthlyIncome'].max() * 1.18)
    for i, v in enumerate(prom_sal['MonthlyIncome']):
        ax_ej2.text(i, v + 150, f'${v:,.0f}', ha='center', fontweight='bold')
    st.pyplot(fig_ej2)
''')

