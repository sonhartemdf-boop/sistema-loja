import streamlit as st

# Configuração da página
st.set_page_config(page_title="Casa das Prateleiras", layout="wide")

st.title("🏛️ SISTEMA CASA DAS PRATELEIRAS")

# Menu na lateral
menu = st.sidebar.selectbox("ESCOLHA UMA OPÇÃO:", ["Início", "🛒 Realizar Venda", "📦 Cadastrar Produto", "📊 Relatório"])

if menu == "Início":
    st.write("### Bem-vindo ao sistema de gestão.")
    st.info("Use o menu ao lado para navegar.")

elif menu == "🛒 Realizar Venda":
    st.header("Frente de Loja")
    
    col1, col2 = st.columns(2)
    with col1:
        produto = st.selectbox("Selecione o Produto:", ["Prateleira de Aço", "Estante de Madeira", "Suporte Reforçado"])
        quantidade = st.number_input("Quantidade:", min_value=1, step=1)
    
    with col2:
        # Exemplo de preço automático
        precos = {"Prateleira de Aço": 120.00, "Estante de Madeira": 250.00, "Suporte Reforçado": 15.00}
        preco_unitario = precos.get(produto, 0)
        total = preco_unitario * quantidade
        
        st.metric("Preço Unitário", f"R$ {preco_unitario:.2f}")
        st.metric("TOTAL A PAGAR", f"R$ {total:.2f}")

    if st.button("Confirmar Venda ✅"):
        st.success(f"Venda de {quantidade} {produto}(s) realizada com sucesso!")

elif menu == "📦 Cadastrar Produto":
    st.header("Cadastro de Itens")
    nome = st.text_input("Nome do Produto:")
    preco_custo = st.number_input("Preço de Custo:", min_value=0.0)
    preco_venda = st.number_input("Preço de Venda:", min_value=0.0)
    
    if st.button("Salvar Produto"):
        st.success(f"O produto '{nome}' foi salvo no banco de dados!")
