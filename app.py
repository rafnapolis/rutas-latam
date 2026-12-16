import streamlit as st
import pandas as pd
from engine import buscar_y_calcular
from pdf_builder import generar_pdf_comparativo
from config import BRAND_CONFIG

st.set_page_config(page_title=BRAND_CONFIG["nombre_empresa"], layout="wide")

if "consultas_realizadas" not in st.session_state:
    st.session_state.consultas_realizadas = 0

st.title(BRAND_CONFIG["nombre_empresa"])
st.caption(BRAND_CONFIG["subtitulo"])

col1, col2, col3, col4 = st.columns(4)
origen = col1.text_input("Origen", "Bahía Blanca")
destino = col2.selectbox("Destino", ["Temuco", "Valdivia", "Santiago de Chile", "Lima", "Bogotá"])
fecha = col3.date_input("Fecha de salida")
adultos = col4.number_input("Adultos", min_value=1, max_value=6, value=1)

if st.button("Buscar y Comparar Rutas", type="primary"):
    if st.session_state.consultas_realizadas >= BRAND_CONFIG["max_consultas_gratis"]:
        st.warning("Alcanzaste el límite de pruebas gratuitas. Contactanos para activar la versión completa o licencia Marca Blanca.")
    else:
        st.session_state.consultas_realizadas += 1
        res = buscar_y_calcular(origen, destino, adultos)

        st.subheader("1. Opciones en Micro")
        if res["micros"]:
            st.dataframe(pd.DataFrame(res["micros"])[["operador", "salida", "llegada_estimada", "conexiones", "servicio", "moneda", "precio_total"]], use_container_width=True)
        else:
            st.info("No hay micros cargados para este tramo.")

        st.subheader("2. Opciones en Vuelo")
        if res["vuelos"]:
            st.dataframe(pd.DataFrame(res["vuelos"])[["operador", "salida", "llegada_estimada", "conexiones", "servicio", "moneda", "precio_total"]], use_container_width=True)
        else:
            st.info("No hay vuelos cargados para este tramo.")

        pdf_bytes = generar_pdf_comparativo(origen, destino, str(fecha), adultos, res)
        st.download_button(
            label="Descargar Comparativa en PDF",
            data=pdf_bytes,
            file_name=f"cotizacion_{origen}_{destino}_{adultos}pax.pdf".replace(" ", "_").lower(),
            mime="application/pdf"
        )
