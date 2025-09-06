import streamlit as st
import pandas as pd

# Inicializa a lista de registros
if "registros" not in st.session_state:
    st.session_state.registros = []

st.title("💰 Cálculo de Distribuição de Taxas")

# Formulário de entrada
with st.form("form_taxa"):
    nome = st.text_input("Nome do Vendedor")
    valor_total = st.number_input("Acréscimo Recebido (R$)", min_value=0.0, format="%.2f")
    submitted = st.form_submit_button("Adicionar")

    if submitted and nome and valor_total:
        st.session_state.registros.append({"Nome": nome.upper(), "Acréscimo": valor_total})

# Mostrar tabela se houver dados
if st.session_state.registros:
    df = pd.DataFrame(st.session_state.registros)
    df["33% da Casa"] = (df["Acréscimo"] * 0.33).round(2)
    df["Saldo"] = (df["Acréscimo"] - df["33% da Casa"]).round(2)
    df["40% do Garçom"] = (df["Saldo"] * 0.4).round(2)
    df["30% do Staff"] = (df["Saldo"] * 0.3).round(2)
    df["20% da Cozinha"] = (df["Saldo"] * 0.2).round(2)

    # Totais
    total_casa = df["33% da Casa"].sum().round(2)
    total_staff = df["30% do Staff"].sum().round(2)
    total_cozinha = df["20% da Cozinha"].sum().round(2)
    valor_30_por_pessoa = round(total_staff / 6, 2)
    valor_20_por_pessoa = round(total_cozinha / 5, 2)

    # Função para formatar como R$ 1.234,56
    def formatar_reais(valor):
        return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

    df_formatado = df.copy()
    for col in df.columns[1:]:
        df_formatado[col] = df[col].apply(formatar_reais)

    st.dataframe(df_formatado, use_container_width=True)

    st.markdown(f"""
    ### Totais:
    - **Total 33% da Casa:** {formatar_reais(total_casa)}
    - **Total 30% do Staff:** {formatar_reais(total_staff)}
    - **Total 20% da Cozinha:** {formatar_reais(total_cozinha)}
    - **30% Staff - Valor distribuído para 6 pessoas:** {formatar_reais(valor_30_por_pessoa)}
    - **20% Cozinha - Valor distribuído para 5 pessoas:** {formatar_reais(valor_20_por_pessoa)}
    """)

    # Botão limpar
    if st.button("🧹 Limpar Tudo"):
        st.session_state.registros = []



