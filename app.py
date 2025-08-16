import streamlit as st
from utils.supabase_utils import salvar_interacao
from utils.pubmed import buscar_artigos
from utils.patents import buscar_patentes
from utils.insights import gerar_gap
import pandas as pd

st.set_page_config(page_title="Jornada de Inovação Médica", layout="wide")
st.title("🧠 Jornada Interativa de Inovação em Saúde")

tema = st.text_input("Digite um tema (ex: tratamento de diabetes, covid-19):")

if tema:
    with st.spinner("🔍 Buscando artigos e patentes..."):
        # Inicializa as variáveis vazias
        artigos, patentes, gap = [], [], ""

        # Busca artigos científicos
        try:
            artigos = buscar_artigos(tema)
        except Exception as e:
            st.error("❌ Erro ao buscar artigos.")
            st.exception(e)

        # Busca patentes
        try:
            patentes = buscar_patentes(tema)
        except Exception as e:
            st.error("❌ Erro ao buscar patentes.")
            st.exception(e)

        # Geração de gap de inovação
        try:
            gap = gerar_gap(tema)
        except Exception as e:
            st.error("❌ Erro ao gerar insights de inovação.")
            st.exception(e)

        # Resultados de Artigos
    st.subheader("📚 Artigos Científicos")
    if artigos:
        st.dataframe(pd.DataFrame(artigos))
        salvar_interacao(tema, "Artigos", artigos)
    else:
        st.info("Nenhum artigo encontrado.")

    # Resultados de Patentes
    st.subheader("📄 Patentes Relacionadas")
    if patentes:
        st.dataframe(pd.DataFrame(patentes))
        salvar_interacao(tema, "Patentes", patentes)
    else:
        st.info("Nenhuma patente encontrada.")

    # Insights
    st.subheader("💡 Oportunidade de Inovação")
    if gap:
        st.warning(gap)
        salvar_interacao(tema, "Insight", gap)
    else:
        st.info("Nenhum insight gerado.")
