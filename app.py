import streamlit as st
import pandas as pd
from pymongo import MongoClient
from faker import Faker
import os
import random
from datetime import datetime, timedelta

# --- Configuração do MongoDB (Conexão) ---
# Pega as variáveis de ambiente definidas no docker-compose
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/") # Fallback para teste local
DB_NAME = os.getenv("DB_NAME", "eshop_db")

@st.cache_resource
def get_mongo_client():
    """Conecta ao MongoDB e retorna o cliente."""
    try:
        client = MongoClient(MONGO_URI)
        db = client[DB_NAME]
        return db
    except Exception as e:
        st.error(f"Erro ao conectar ao MongoDB: {e}")
        st.stop()

db = get_mongo_client()
collection = db["pedidos"] # Nome da coleção para os dados de pedidos

# --- Funções de Manipulação de Dados ---

def gerar_pedido_fake():
    """Gera um registro de pedido de e-commerce falso."""
    fake = Faker('pt_BR')
    produtos = ["Smartphone X", "Notebook Gamer", "Smartwatch A", "Fone Bluetooth", "Câmera DSLR"]
    regioes = ["Sudeste", "Sul", "Nordeste", "Norte", "Centro-Oeste"]
    
    data_pedido = fake.date_time_between(start_date='-1y', end_date='now')
    
    return {
        "cliente_nome": fake.name(),
        "produto": random.choice(produtos),
        "valor": round(random.uniform(50.0, 5000.0), 2),
        "regiao": random.choice(regioes),
        "data_pedido": data_pedido.strftime("%Y-%m-%d %H:%M:%S"),
        "status": random.choice(["Enviado", "Processando", "Entregue", "Cancelado"])
    }

def inserir_dados_iniciais(num_registros=1000):
    """Insere um grande volume de dados (Big Data simulado) se a coleção estiver vazia."""
    if collection.count_documents({}) == 0:
        st.info(f"Coleção vazia. Inserindo {num_registros} registros de exemplo...")
        dados = [gerar_pedido_fake() for _ in range(num_registros)]
        collection.insert_many(dados)
        st.success(f"Dados iniciais inseridos com sucesso!")

# --- Funcionalidade 1: Inserção de Dados (Obrigatória) ---
def inserir_pedido_manual(nome, produto, valor, regiao):
    """Insere um único pedido na coleção."""
    pedido = {
        "cliente_nome": nome,
        "produto": produto,
        "valor": float(valor),
        "regiao": regiao,
        "data_pedido": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "status": "Processando"
    }
    collection.insert_one(pedido)
    st.success("Pedido inserido com sucesso!")

# --- Funcionalidade 2: Concatenação/Manipulação de Dados (Obrigatória) ---
def consultar_e_manipular_dados():
    """Busca dados e realiza manipulação (ex: calcular total de vendas por região)."""
    # Consulta (Aggreation) para simular manipulação de Big Data
    pipeline = [
        {"$group": {"_id": "$regiao", "total_vendas": {"$sum": "$valor"}}},
        {"$sort": {"total_vendas": -1}}
    ]
    
    resultados = list(collection.aggregate(pipeline))
    df = pd.DataFrame(resultados)
    
    # Renomeia as colunas para exibição amigável
    df.columns = ['Região', 'Total de Vendas (R$)']
    
    return df

# --- Funcionalidade 3: Consultas e Visualização (Obrigatória) ---
def buscar_pedidos(filtro={}):
    """Busca dados no MongoDB e retorna como DataFrame."""
    cursor = collection.find(filtro, {"_id": 0})
    df = pd.DataFrame(list(cursor))
    return df

# --- Interface Streamlit ---

st.set_page_config(layout="wide", page_title="E-Shop Brasil - Big Data Dashboard")

st.title("🛒 Dashboard de Gestão E-Shop Brasil")
st.subheader(f"Simulação de Gerenciamento e Análise de Dados (MongoDB + Streamlit)")

# Garante que os dados iniciais existam
inserir_dados_iniciais(num_registros=5000)

st.sidebar.header("Navegação")
menu = st.sidebar.radio("Selecione a Ação", ["Visualização Geral", "Inserir Novo Pedido", "Editar/Excluir Dados", "Análise Big Data"])

# --------------------------
# Opção 1: Visualização Geral
# --------------------------
if menu == "Visualização Geral":
    st.header("Visão Geral dos Últimos Pedidos")
    
    df_pedidos = buscar_pedidos().tail(200) # Exibe os últimos 200
    st.write(f"Total de registros na base: **{collection.count_documents({})}**")
    
    st.dataframe(df_pedidos, use_container_width=True)

# --------------------------
# Opção 2: Inserir Novo Pedido
# --------------------------
elif menu == "Inserir Novo Pedido":
    st.header("Registro Manual de Novo Pedido")
    with st.form(key='form_inserir'):
        col1, col2 = st.columns(2)
        with col1:
            nome = st.text_input("Nome do Cliente:")
            produto = st.selectbox("Produto:", ["Smartphone X", "Notebook Gamer", "Câmera DSLR", "Outro"])
        with col2:
            regiao = st.selectbox("Região:", ["Sudeste", "Sul", "Nordeste", "Norte", "Centro-Oeste"])
            valor = st.number_input("Valor (R$):", min_value=1.0, format="%.2f")
            
        submit_button = st.form_submit_button(label='Inserir Pedido')
        
        if submit_button:
            if nome and produto and valor:
                inserir_pedido_manual(nome, produto, valor, regiao)
            else:
                st.error("Preencha todos os campos obrigatórios.")
                
# --------------------------
# Opção 3: Editar/Excluir Dados (Obrigatória)
# --------------------------
elif menu == "Editar/Excluir Dados":
    st.header("Gerenciar Pedidos")
    
    # Busca e exibe os pedidos (apenas para referência)
    df_gerenciar = buscar_pedidos().head(100)
    st.subheader("Últimos Pedidos para Gerenciamento")
    st.dataframe(df_gerenciar, use_container_width=True)
    
    # Seleção do pedido para edição/exclusão (ex: pelo nome do cliente e produto)
    st.markdown("---")
    st.subheader("Editar ou Excluir um Registro")
    
    cliente_select = st.selectbox("Selecione o Cliente:", df_gerenciar['cliente_nome'].unique())
    produto_select = st.selectbox("Selecione o Produto (deste cliente):", df_gerenciar[df_gerenciar['cliente_nome'] == cliente_select]['produto'].unique())
    
    # Identifica o registro para manipulação (usando a primeira ocorrência para simplificar)
    registro_id = collection.find_one({"cliente_nome": cliente_select, "produto": produto_select}, {"_id": 1})['_id'] if collection.find_one({"cliente_nome": cliente_select, "produto": produto_select}) else None
    
    if registro_id:
        
        # Excluir
        if st.button("🚫 Excluir Este Pedido"):
            collection.delete_one({"_id": registro_id})
            st.success(f"Pedido de {cliente_select} ({produto_select}) excluído com sucesso!")
            st.experimental_rerun()

        # Editar (Exemplo: Atualizar Status)
        st.markdown("**Editar Status do Pedido:**")
        novo_status = st.selectbox("Novo Status:", ["Enviado", "Processando", "Entregue", "Cancelado"])
        
        if st.button("✏️ Atualizar Status"):
            collection.update_one(
                {"_id": registro_id},
                {"$set": {"status": novo_status, "data_atualizacao": datetime.now().strftime("%Y-%m-%d %H:%M:%S")}}
            )
            st.success(f"Status do pedido de {cliente_select} atualizado para '{novo_status}'!")
            st.experimental_rerun()

    else:
        st.info("Selecione um cliente e produto válidos para gerenciar.")


# --------------------------
# Opção 4: Análise Big Data (Concatenação/Aggreagation)
# --------------------------
elif menu == "Análise Big Data":
    st.header("💰 Análise de Faturamento por Região")
    
    df_analise = consultar_e_manipular_dados()
    
    st.subheader("Total de Vendas Agregadas por Região")
    st.dataframe(df_analise, use_container_width=True)
    
    st.subheader("Visualização Gráfica")
    st.bar_chart(df_analise.set_index('Região'))
    
    st.markdown("""
        > **Simulação Big Data:** Esta análise de agregação e concatenação de dados (group by / sum) 
        demonstra o uso do poder do MongoDB para realizar cálculos complexos em grandes volumes 
        de dados, fundamental para a tomada de decisão na E-Shop Brasil.
    """)