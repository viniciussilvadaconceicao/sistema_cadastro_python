# Sistema Acadêmico com Python e PostgreSQL

Projeto acadêmico desenvolvido na disciplina de **Banco de Dados Relacional**, com foco na integração entre **Python** e **PostgreSQL**.

A aplicação utiliza **Tkinter** para interface gráfica e permite executar comandos SQL e realizar cadastros básicos no banco de dados.

---

## 🎯 Objetivo do Projeto

Desenvolver uma aplicação simples capaz de:

- Conectar-se a um banco de dados PostgreSQL
- Executar comandos SQL livremente
- Realizar cadastros utilizando operações CRUD

O projeto simula um **sistema acadêmico/organizacional**, com gerenciamento de departamentos, funcionários e projetos.

---

## 🛠 Tecnologias Utilizadas

- Python  
- Tkinter  
- PostgreSQL  
- psycopg2  
- SQL  

---

## 📚 Funcionalidades

- Conexão com PostgreSQL informando **usuário, senha e banco**
- Campo de **SQL livre** para execução de comandos (`SELECT`, `INSERT`, `UPDATE`, `DELETE`)
- Exibição do resultado das consultas na interface
- Cadastro de departamentos, funcionários e projetos

---

## 🧠 Conceitos Aplicados

- Modelagem de banco de dados relacional
- Chaves primária e estrangeira
- Operações CRUD
- Views e triggers no PostgreSQL
- Integração Python ↔ Banco de Dados

---

## Autor
Vinicius Silva – Estudante de Engenharia de Software (6º período)

## ▶️ Como Executar o Projeto

```bash
pip install psycopg2
python app.py
