import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from data import generar_datos

# ── Configuración de página ──────────────────────────────────────────────────
st.set_page_config(
    page_title="Dashboard Semanal – Hospital",
    page_icon="🏥",
    layout="wide"
)

# ── Datos ────────────────────────────────────────────────────────────────────
df, dias, nombres_dias, diagnosticos, areas = generar_datos()

# ── Encabezado ───────────────────────────────────────────────────────────────
st.title("🏥 Dashboard Semanal – Hospital General")
fecha_inicio = dias[0].strftime("%d %b")
fecha_fin    = dias[-1].strftime("%d %b %Y")
st.caption(f"Semana del {fecha_inicio} al {fecha_fin}  ·  Reporte para junta directiva")
st.divider()

# ── Sidebar: filtros ─────────────────────────────────────────────────────────
with st.sidebar:
    st.header("Filtros")
    area_sel = st.multiselect(
        "Área hospitalaria",
        options=areas,
        default=areas
    )
    diag_sel = st.multiselect(
        "Diagnóstico",
        options=diagnosticos,
        default=diagnosticos
    )
    st.divider()
    st.caption("Datos simulados con fines demostrativos.")

# Aplicar filtros
mask = df["area"].isin(area_sel) & df["diagnostico"].isin(diag_sel)
dff  = df[mask]

# ── KPIs ─────────────────────────────────────────────────────────────────────
total       = len(dff)
altas       = dff["fue_dado_de_alta"].sum()
tasa_alta   = altas / total * 100 if total else 0
estancia_avg = dff["dias_estancia"].mean()
criticos    = len(dff[dff["area"] == "UCI"])

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total de ingresos",      f"{total:,}")
c2.metric("Pacientes dados de alta", f"{altas:,}",  f"{tasa_alta:.1f}% tasa de alta")
c3.metric("Estancia promedio",       f"{estancia_avg:.1f} días")
c4.metric("Pacientes en UCI",        f"{criticos}")

st.divider()

# ── Fila 1: Ingresos por día  +  Distribución por área ───────────────────────
col_a, col_b = st.columns([3, 2])

with col_a:
    st.subheader("Ingresos diarios")
    orden = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
    ing_dia = (
        dff.groupby("dia_semana")
        .size()
        .reindex(orden)
        .reset_index(name="pacientes")
    )
    fig_bar = px.bar(
        ing_dia,
        x="dia_semana", y="pacientes",
        color="pacientes",
        color_continuous_scale="Blues",
        labels={"dia_semana": "Día", "pacientes": "Ingresos"},
        text="pacientes"
    )
    fig_bar.update_traces(textposition="outside")
    fig_bar.update_layout(
        coloraxis_showscale=False,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, b=10)
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_b:
    st.subheader("Ingresos por área")
    por_area = dff.groupby("area").size().reset_index(name="pacientes")
    fig_pie = px.pie(
        por_area, names="area", values="pacientes",
        hole=0.45,
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig_pie.update_layout(
        margin=dict(t=10, b=10),
        paper_bgcolor="rgba(0,0,0,0)"
    )
    st.plotly_chart(fig_pie, use_container_width=True)

# ── Fila 2: Diagnósticos  +  Pirámide de edades ──────────────────────────────
col_c, col_d = st.columns([2, 3])

with col_c:
    st.subheader("Top diagnósticos")
    top_diag = (
        dff.groupby("diagnostico")
        .size()
        .sort_values(ascending=True)
        .reset_index(name="casos")
    )
    fig_diag = px.bar(
        top_diag,
        x="casos", y="diagnostico",
        orientation="h",
        color="casos",
        color_continuous_scale="Teal",
        labels={"diagnostico": "", "casos": "Casos"},
        text="casos"
    )
    fig_diag.update_traces(textposition="outside")
    fig_diag.update_layout(
        coloraxis_showscale=False,
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, b=10)
    )
    st.plotly_chart(fig_diag, use_container_width=True)

with col_d:
    st.subheader("Distribución de edades por sexo")
    bins   = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90]
    labels = ["0-9","10-19","20-29","30-39","40-49","50-59","60-69","70-79","80+"]
    dff2 = dff.copy()
    dff2["grupo_edad"] = pd.cut(dff2["edad"], bins=bins, labels=labels, right=False)

    masc = dff2[dff2["sexo"] == "Masculino"].groupby("grupo_edad", observed=False).size()
    fem  = dff2[dff2["sexo"] == "Femenino"].groupby("grupo_edad", observed=False).size()

    fig_pir = go.Figure()
    fig_pir.add_trace(go.Bar(
        y=labels, x=-masc.values, orientation="h",
        name="Masculino", marker_color="#378ADD",
        text=[str(v) for v in masc.values],
        textposition="inside"
    ))
    fig_pir.add_trace(go.Bar(
        y=labels, x=fem.values, orientation="h",
        name="Femenino", marker_color="#D4537E",
        text=[str(v) for v in fem.values],
        textposition="inside"
    ))
    fig_pir.update_layout(
        barmode="overlay",
        bargap=0.1,
        xaxis=dict(tickvals=[-30,-20,-10,0,10,20,30],
                   ticktext=["30","20","10","0","10","20","30"]),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, b=10),
        legend=dict(orientation="h", yanchor="bottom", y=1.02)
    )
    st.plotly_chart(fig_pir, use_container_width=True)

# ── Fila 3: Estancia promedio por área ───────────────────────────────────────
st.subheader("Estancia promedio (días) por área")
est_area = (
    dff.groupby("area")["dias_estancia"]
    .mean()
    .round(1)
    .reset_index()
    .rename(columns={"dias_estancia": "días promedio"})
    .sort_values("días promedio", ascending=False)
)
fig_est = px.bar(
    est_area, x="area", y="días promedio",
    color="días promedio",
    color_continuous_scale="Oranges",
    text="días promedio",
    labels={"area": "Área", "días promedio": "Días promedio"}
)
fig_est.update_traces(textposition="outside")
fig_est.update_layout(
    coloraxis_showscale=False,
    plot_bgcolor="rgba(0,0,0,0)",
    paper_bgcolor="rgba(0,0,0,0)",
    margin=dict(t=10, b=30)
)
st.plotly_chart(fig_est, use_container_width=True)

# ── Tabla detalle ─────────────────────────────────────────────────────────────
with st.expander("Ver tabla de pacientes"):
    cols_mostrar = ["id", "dia_semana", "area", "diagnostico", "sexo", "edad",
                    "dias_estancia", "fue_dado_de_alta"]
    st.dataframe(
        dff[cols_mostrar].rename(columns={
            "id": "ID", "dia_semana": "Día",
            "area": "Área", "diagnostico": "Diagnóstico",
            "sexo": "Sexo", "edad": "Edad",
            "dias_estancia": "Estancia (días)",
            "fue_dado_de_alta": "Alta"
        }),
        use_container_width=True,
        hide_index=True
    )
