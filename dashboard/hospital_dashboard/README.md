# Dashboard Semanal – Hospital General

App interactiva construida con **Streamlit** y **Plotly** para presentar el resumen semanal de ingresos hospitalarios en junta directiva.

## Qué muestra

- KPIs clave: ingresos totales, altas, estancia promedio, pacientes en UCI
- Ingresos diarios (lunes a domingo)
- Distribución por área hospitalaria
- Top diagnósticos de la semana
- Pirámide de edades por sexo
- Estancia promedio por área
- Tabla filtrable de pacientes

## Ejecutar localmente

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Estructura

```
hospital_dashboard/
├── app.py            # Dashboard principal
├── data.py           # Generador de datos simulados
├── requirements.txt  # Dependencias
└── README.md
```

> Los datos son simulados con fines demostrativos.
