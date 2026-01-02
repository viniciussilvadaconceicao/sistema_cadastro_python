import tkinter as tk
from tkinter import messagebox
import psycopg2

def conectar():
    return psycopg2.connect(
        dbname=entry_db.get(),
        user=entry_user.get(),
        password=entry_pass.get(),
        host="localhost"
    )

def executar_sql():
    try:
        resultado_text.delete("1.0", tk.END)

        comando = entry_sql.get("1.0", "end-1c")
        conn = conectar()
        cur = conn.cursor()
        cur.execute(comando)

        if comando.strip().lower().startswith("select"):
            dados = cur.fetchall()
            for linha in dados:
                resultado_text.insert(tk.END, str(linha) + "\n")
        else:
            conn.commit()
            resultado_text.insert(tk.END, "Comando executado com sucesso!")

        cur.close()
        conn.close()

    except Exception as e:
        messagebox.showerror("Erro", str(e))

def cadastrar_departamento():
    try:
        conn = conectar()
        cur = conn.cursor()

        cur.execute(
            "INSERT INTO departamento (nome_departamento) VALUES (%s)",
            (entry_dep_nome.get(),)
        )

        conn.commit()
        cur.close()
        conn.close()

        messagebox.showinfo("Cadastro", "Departamento cadastrado com sucesso!")

    except Exception as e:
        messagebox.showerror("Erro", str(e))

def cadastrar_funcionario():
    try:
        conn = conectar()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO funcionarios
            (nome_funcionario, cargo, salario, id_departamento)
            VALUES (%s, %s, %s, %s)
        """, (
            entry_fun_nome.get(),
            entry_fun_cargo.get(),
            float(entry_fun_salario.get()),
            int(entry_fun_dep.get())
        ))

        conn.commit()
        cur.close()
        conn.close()

        messagebox.showinfo("Cadastro", "Funcionário cadastrado com sucesso!")

    except Exception as e:
        messagebox.showerror("Erro", str(e))

def cadastrar_projeto():
    try:
        conn = conectar()
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO projetos
            (nome_projeto, descricao, id_departamento)
            VALUES (%s, %s, %s)
        """, (
            entry_proj_nome.get(),
            entry_proj_desc.get(),
            int(entry_proj_dep.get())
        ))

        conn.commit()
        cur.close()
        conn.close()

        messagebox.showinfo("Cadastro", "Projeto cadastrado com sucesso!")

    except Exception as e:
        messagebox.showerror("Erro", str(e))

janela = tk.Tk()
janela.title("Gerenciador PostgreSQL")

tk.Label(janela, text="Usuário:").grid(row=0, column=0)
entry_user = tk.Entry(janela)
entry_user.grid(row=0, column=1)

tk.Label(janela, text="Senha:").grid(row=1, column=0)
entry_pass = tk.Entry(janela, show="*")
entry_pass.grid(row=1, column=1)

tk.Label(janela, text="Banco:").grid(row=2, column=0)
entry_db = tk.Entry(janela)
entry_db.grid(row=2, column=1)

tk.Label(janela, text="SQL Livre:").grid(row=3, column=0)
entry_sql = tk.Text(janela, height=4, width=45)
entry_sql.grid(row=3, column=1)

tk.Button(janela, text="Executar SQL", command=executar_sql).grid(row=4, column=1)

tk.Label(janela, text="Resultado:").grid(row=5, column=0)
resultado_text = tk.Text(janela, height=6, width=45)
resultado_text.grid(row=5, column=1)

tk.Label(janela, text="Cadastrar Departamento").grid(row=6, column=0, columnspan=2)
tk.Label(janela, text="Nome:").grid(row=7, column=0)
entry_dep_nome = tk.Entry(janela)
entry_dep_nome.grid(row=7, column=1)
tk.Button(janela, text="Cadastrar", command=cadastrar_departamento).grid(row=8, column=1)

tk.Label(janela, text="Cadastrar Funcionário").grid(row=9, column=0, columnspan=2)

tk.Label(janela, text="Nome:").grid(row=10, column=0)
entry_fun_nome = tk.Entry(janela)
entry_fun_nome.grid(row=10, column=1)

tk.Label(janela, text="Cargo:").grid(row=11, column=0)
entry_fun_cargo = tk.Entry(janela)
entry_fun_cargo.grid(row=11, column=1)

tk.Label(janela, text="Salário:").grid(row=12, column=0)
entry_fun_salario = tk.Entry(janela)
entry_fun_salario.grid(row=12, column=1)

tk.Label(janela, text="ID Departamento:").grid(row=13, column=0)
entry_fun_dep = tk.Entry(janela)
entry_fun_dep.grid(row=13, column=1)

tk.Button(janela, text="Cadastrar", command=cadastrar_funcionario).grid(row=14, column=1)

tk.Label(janela, text="Cadastrar Projeto").grid(row=15, column=0, columnspan=2)

tk.Label(janela, text="Nome:").grid(row=16, column=0)
entry_proj_nome = tk.Entry(janela)
entry_proj_nome.grid(row=16, column=1)

tk.Label(janela, text="Descrição:").grid(row=17, column=0)
entry_proj_desc = tk.Entry(janela)
entry_proj_desc.grid(row=17, column=1)

tk.Label(janela, text="ID Departamento:").grid(row=18, column=0)
entry_proj_dep = tk.Entry(janela)
entry_proj_dep.grid(row=18, column=1)

tk.Button(janela, text="Cadastrar", command=cadastrar_projeto).grid(row=19, column=1)

janela.mainloop()
