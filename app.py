import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="LotoElite", page_icon="🎯")
st.title("🎯 LotoElite – Funcionando!")
st.success("Etapa 1 concluída com sucesso")

if st.button("Gerar 5 jogos"):
    jogos = [sorted(random.sample(range(1,61),6)) for _ in range(5)]
    st.dataframe(pd.DataFrame(jogos, columns=[f"N{i}" for i in range(1,7)]))
