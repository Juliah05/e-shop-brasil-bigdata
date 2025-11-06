# 🛒 Aplicação Prática de Tecnologias de Banco de Dados e Big Data na E-Shop Brasil

**Autor(a):** Julia Helena Souza Santos (Exemplo)
**Instituição:** UNIFECAF

## 📝 Introdução: Contexto do Problema e Objetivos

Este projeto prático visa simular um ambiente de gestão e análise de dados para a E-Shop Brasil, utilizando tecnologias modernas de containerização e bancos de dados não relacionais.

O objetivo principal é demonstrar a capacidade de:
1.  Gerenciar **grandes volumes de dados** semi-estruturados (simulando Big Data) utilizando **MongoDB**.
2.  Prover uma **interface gráfica** amigável (**Streamlit**) para manipulação (CRUD) e análise de dados.
3.  Orquestrar o ambiente de forma eficiente utilizando **Docker e Docker Compose**.

## 💻 Tecnologias Utilizadas

| Tecnologia | Função |
| :--- | :--- |
| **Docker / Docker Compose** | Containerização e orquestração do ambiente (MongoDB + App Python). |
| **MongoDB** | Banco de dados NoSQL, ideal para escalabilidade e alta disponibilidade de dados de e-commerce (pedidos, logs, comportamento). |
| **Streamlit** | Framework Python para criação rápida de interfaces de usuário (Dashboards) para visualização e manipulação de dados. |
| **Python** | Linguagem de programação para lógica da aplicação, manipulação de dados (Pandas) e conexão com o banco (PyMongo). |

## 💡 Descrição da Aplicação

A aplicação `app.py` em Streamlit funciona como um Painel de Gerenciamento da E-Shop Brasil com as seguintes funcionalidades obrigatórias:

* **Inserção de dados no MongoDB:**
    * Geração automática de **5000+ registros falsos** de pedidos ao iniciar o container (`faker`).
    * Formulário manual para inserção de novos pedidos.
* **Manipulação e Gerenciamento (CRUD):**
    * Funcionalidades de **Edição e Exclusão** de registros de pedidos via interface.
* **Concatenação de Dados (Análise):**
    * Realiza uma consulta de **agregação (Group By e Sum)** no MongoDB para calcular o **Total de Vendas por Região**, simulando a análise de Big Data.
* **Consultas e Exibição:**
    * Exibe tabelas dos últimos pedidos e gráficos de barras para a análise regional.

## ⚙️ Comandos para Execução

Certifique-se de ter o Docker e o Docker Compose instalados.

1.  **Construir e Iniciar os Containers:**
    ```bash
    docker-compose up --build -d
    ```

2.  **Acessar a Aplicação:**
    Abra seu navegador e acesse:
    ```
    http://localhost:8501
    ```

3.  **Visualizar Logs (Opcional):**
    ```bash
    docker logs streamlit_e-shop -f
    ```

4.  **Parar o Ambiente:**
    ```bash
    docker-compose down
    ```

## 📸 Testes e Exemplos 


### Exemplo 1: Dashboard Geral e Total de Registros

![alt text](image-1.png)

### Exemplo 2: Análise Big Data (Agregação de Vendas)

![alt text](image.png)
