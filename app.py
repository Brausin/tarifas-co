"""Punto de entrada de la app Streamlit de tarifas-co."""

import streamlit as st

st.set_page_config(
    page_title="Tarifas CO",
    page_icon=":material/price_check:",
    layout="wide",
    initial_sidebar_state="expanded",
)

from tarifas_co.datos import TARIFAS_2024, categorias
from tarifas_co.comparador import buscar, posicion_relativa, a_csv

# ── Estilos mínimos ───────────────────────────────────────────────────────────
st.markdown("""
<style>
[data-testid="stAppViewContainer"] { background: #0F172A; }
[data-testid="stSidebar"] { background: #1E293B; }
h1, h2, h3 { color: #F8FAFC; }
.tco-kpi { background: #1E293B; border-radius: 10px; padding: 18px 22px; }
.tco-kpi .label { font-size: 11px; color: #94A3B8; text-transform: uppercase; letter-spacing: .07em; }
.tco-kpi .valor { font-size: 26px; font-weight: 700; color: #F59E0B; }
.badge-bajo  { background:#7F1D1D; color:#FCA5A5; padding:2px 10px; border-radius:99px; font-size:12px; }
.badge-rango { background:#14532D; color:#86EFAC; padding:2px 10px; border-radius:99px; font-size:12px; }
.badge-sobre { background:#1E3A5F; color:#93C5FD; padding:2px 10px; border-radius:99px; font-size:12px; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar — navegación ─────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## Tarifas CO")
    st.caption("Referencia de mercado 2024 · Colombia")
    pagina = st.radio(
        "Sección",
        ["Explorador de tarifas", "Evalúa tu tarifa"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Datos: encuesta mercado 2024. Orientativos, no vinculantes.")

# ── Página 1: Explorador ─────────────────────────────────────────────────────
if pagina == "Explorador de tarifas":
    st.title("Explorador de tarifas")
    st.caption("Busca y filtra rangos de referencia por especialidad, categoría y nivel.")

    col_a, col_b, col_c = st.columns([3, 2, 2])
    with col_a:
        texto = st.text_input("Buscar especialidad", placeholder="python, diseño, marketing…")
    with col_b:
        cats = ["Todas"] + categorias()
        cat_sel = st.selectbox("Categoría", cats)
    with col_c:
        nivel_sel = st.selectbox("Nivel", ["Todos", "Junior", "Mid", "Senior"])

    resultados = buscar(
        texto=texto,
        categoria=None if cat_sel == "Todas" else cat_sel,
        nivel=None if nivel_sel == "Todos" else nivel_sel,
    )

    st.divider()

    if not resultados:
        st.info("Sin resultados para los filtros seleccionados.")
    else:
        # KPIs resumen
        kc1, kc2, kc3 = st.columns(3)
        medias_cop = [r.tarifa_hora_media_cop for r in resultados]
        kc1.markdown(
            f'<div class="tco-kpi"><div class="label">Especialidades</div>'
            f'<div class="valor">{len(resultados)}</div></div>',
            unsafe_allow_html=True,
        )
        kc2.markdown(
            f'<div class="tco-kpi"><div class="label">Media por hora (COP)</div>'
            f'<div class="valor">$ {sum(medias_cop)//len(medias_cop):,.0f}'.replace(",", ".") +
            f'</div></div>',
            unsafe_allow_html=True,
        )
        kc3.markdown(
            f'<div class="tco-kpi"><div class="label">Media por hora (USD)</div>'
            f'<div class="valor">$ {sum(r.tarifa_hora_media_usd for r in resultados)/len(resultados):.1f}</div></div>',
            unsafe_allow_html=True,
        )

        st.markdown("")

        # Tabla
        import pandas as pd
        filas = []
        for r in resultados:
            filas.append({
                "Especialidad": r.especialidad,
                "Categoría": r.categoria,
                "Nivel": r.nivel,
                "Mín/h (COP)": f"$ {r.tarifa_hora_min_cop:,.0f}".replace(",", "."),
                "Máx/h (COP)": f"$ {r.tarifa_hora_max_cop:,.0f}".replace(",", "."),
                "Media/h (USD)": f"$ {r.tarifa_hora_media_usd}",
                "Mín/mes (COP)": f"$ {r.tarifa_mes_min_cop:,.0f}".replace(",", "."),
                "Máx/mes (COP)": f"$ {r.tarifa_mes_max_cop:,.0f}".replace(",", "."),
            })
        st.dataframe(pd.DataFrame(filas), use_container_width=True, hide_index=True)

        csv_str = a_csv(resultados)
        st.download_button(
            "Descargar CSV",
            data=csv_str.encode("utf-8"),
            file_name="tarifas_co_filtrado.csv",
            mime="text/csv",
        )

# ── Página 2: Evalúa tu tarifa ───────────────────────────────────────────────
else:
    st.title("Evalúa tu tarifa")
    st.caption("Compara tu tarifa por hora contra el rango de mercado para tu especialidad y nivel.")

    especialidades = sorted({t.especialidad for t in TARIFAS_2024})
    niveles = ["Junior", "Mid", "Senior"]

    col1, col2, col3 = st.columns(3)
    with col1:
        esp_sel = st.selectbox("Especialidad", especialidades)
    with col2:
        niv_sel = st.selectbox("Nivel", niveles, index=1)
    with col3:
        mi_tarifa = st.number_input(
            "Tu tarifa (COP/hora)", min_value=1_000, max_value=2_000_000,
            value=80_000, step=5_000,
        )

    coincidencias = [
        t for t in TARIFAS_2024
        if t.especialidad == esp_sel and t.nivel == niv_sel
    ]

    st.divider()

    if not coincidencias:
        st.warning("No hay referencia de mercado para esa combinación.")
    else:
        ref = coincidencias[0]
        pos = posicion_relativa(mi_tarifa, esp_sel, niv_sel)

        badge_map = {
            "bajo_rango": ('<span class="badge-bajo">Por debajo del rango</span>', "Tu tarifa está por debajo del mercado."),
            "en_rango":   ('<span class="badge-rango">Dentro del rango</span>', "Tu tarifa está alineada con el mercado."),
            "sobre_rango":('<span class="badge-sobre">Por encima del rango</span>', "Tu tarifa supera el rango de referencia."),
        }
        badge_html, msg = badge_map.get(pos, ("", ""))

        st.markdown(f"### {badge_html}", unsafe_allow_html=True)
        st.write(msg)
        st.markdown("")

        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Tu tarifa/h", f"$ {mi_tarifa:,.0f}".replace(",", "."))
        m2.metric("Mín rango/h", f"$ {ref.tarifa_hora_min_cop:,.0f}".replace(",", "."))
        m3.metric("Máx rango/h", f"$ {ref.tarifa_hora_max_cop:,.0f}".replace(",", "."))
        m4.metric("Media/h (USD)", f"$ {ref.tarifa_hora_media_usd}")

        st.markdown("")

        # Barra de progreso visual
        rango = ref.tarifa_hora_max_cop - ref.tarifa_hora_min_cop
        if rango > 0:
            pct = min(max((mi_tarifa - ref.tarifa_hora_min_cop) / rango, 0.0), 1.0)
            st.progress(pct, text=f"Posición en el rango: {pct*100:.0f}%")

        st.info(
            f"Equivalente mensual estimado (176 h): "
            f"**$ {mi_tarifa * 176:,.0f}**".replace(",", ".") +
            f" COP · Rango mercado: "
            f"$ {ref.tarifa_mes_min_cop:,.0f}".replace(",", ".") +
            f" – $ {ref.tarifa_mes_max_cop:,.0f}".replace(",", ".")
        )
