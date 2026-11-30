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

# ==============================================================================
# SECCIÓN 4
# ==============================================================================
st.header('4. Hallazgos Clave y Recomendaciones')
st.markdown('''
toma de decisiones en Gestión Humana:

1. **Factor crítico de retención:** La distribución salarial muestra una fuerte concentración en niveles bajos e intermedios, con valores atípicos altos correspondientes a cargos directivos. Los empleados que deciden salir de la empresa presentan ingresos mensuales considerablemente menores frente a quienes permanecen.
2. **El desgaste por horas extra dispara la fuga de talento:** Aunque la mayoría del personal no realiza horas extra, entre quienes sí las hacen la proporción de renuncias aumenta drásticamente en comparación con quienes mantienen una jornada regular.
3. **Progresión profesional:** Existe una relación casi directa entre el nivel del cargo (*JobLevel*), los años de experiencia total y el ingreso mensual, lo que indica que el crecimiento salarial depende fuertemente de los ascensos jerárquicos.
4. **Acciones recomendadas:** Priorizar revisiones salariales en los niveles operativos y de entrada, y establecer alertas tempranas de sobrecarga laboral en equipos con alto volumen de horas extra.
''')