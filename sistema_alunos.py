import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import pandas as pd

# Lista para armazenar os alunos
alunos = []

# ===== Funções =====
def adicionar_aluno():
    nome = entry_nome.get()
    idade = entry_idade.get()
    curso = entry_curso.get()
    nota = entry_nota.get()

    if not nome or not idade or not curso or not nota:
        messagebox.showwarning("Aviso", "Preencha todos os campos!")
        return

    try:
        idade = int(idade)
        nota = float(nota)
    except:
        messagebox.showerror("Erro", "Idade deve ser inteiro e Nota decimal!")
        return

    alunos.append({"Nome": nome, "Idade": idade, "Curso": curso, "Nota Final": nota})
    atualizar_tabela()
    limpar_campos()

def limpar_campos():
    entry_nome.delete(0, tk.END)
    entry_idade.delete(0, tk.END)
    entry_curso.delete(0, tk.END)
    entry_nota.delete(0, tk.END)

def atualizar_tabela(lista=None):
    if lista is None:
        lista = alunos
    for item in tree.get_children():
        tree.delete(item)
    for aluno in lista:
        tree.insert("", tk.END, values=(aluno["Nome"], aluno["Idade"], aluno["Curso"], aluno["Nota Final"]))

def filtrar_notas():
    try:
        media = float(entry_media.get())
    except:
        messagebox.showerror("Erro", "Digite uma média válida!")
        return
    filtrados = [a for a in alunos if a["Nota Final"] >= media]
    atualizar_tabela(filtrados)

def salvar_csv():
    if not alunos:
        messagebox.showinfo("Aviso", "Nenhum aluno para salvar!")
        return
    df = pd.DataFrame(alunos)
    caminho = filedialog.asksaveasfilename(defaultextension=".csv",
                                           filetypes=[("CSV files", "*.csv")])
    if caminho:
        df.to_csv(caminho, index=False)
        messagebox.showinfo("Sucesso", f"Arquivo salvo em:\n{caminho}")

def carregar_csv():
    try:
        caminho = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
        if not caminho:
            return
        df = pd.read_csv(caminho)
        global alunos
        alunos = df.to_dict(orient="records")
        atualizar_tabela()
        messagebox.showinfo("Sucesso", f"Arquivo carregado de:\n{caminho}")
    except:
        messagebox.showerror("Erro", "Não foi possível carregar o arquivo!")

def exportar_filtrados():
    dados = []
    for item in tree.get_children():
        valores = tree.item(item, "values")
        dados.append({
            "Nome": valores[0],
            "Idade": valores[1],
            "Curso": valores[2],
            "Nota Final": valores[3]
        })
    if not dados:
        messagebox.showinfo("Aviso", "Nenhum dado para exportar!")
        return
    df = pd.DataFrame(dados)
    caminho = filedialog.asksaveasfilename(defaultextension=".csv",
                                           filetypes=[("CSV files", "*.csv")])
    if caminho:
        df.to_csv(caminho, index=False)
        messagebox.showinfo("Sucesso", f"Relatório exportado como:\n{caminho}")

# ===== Interface gráfica =====
janela = tk.Tk()
janela.title("Sistema de Cadastro de Alunos")
janela.geometry("750x500")
janela.configure(bg="#f0f0f0")

# --- Frame Cadastro ---
frame_cadastro = tk.LabelFrame(janela, text="Cadastrar Aluno", padx=10, pady=10)
frame_cadastro.pack(fill="x", padx=10, pady=10)

tk.Label(frame_cadastro, text="Nome:").grid(row=0, column=0)
entry_nome = tk.Entry(frame_cadastro)
entry_nome.grid(row=0, column=1, padx=5)

tk.Label(frame_cadastro, text="Idade:").grid(row=0, column=2)
entry_idade = tk.Entry(frame_cadastro, width=10)
entry_idade.grid(row=0, column=3, padx=5)

tk.Label(frame_cadastro, text="Curso:").grid(row=1, column=0)
entry_curso = tk.Entry(frame_cadastro)
entry_curso.grid(row=1, column=1, padx=5)

tk.Label(frame_cadastro, text="Nota Final:").grid(row=1, column=2)
entry_nota = tk.Entry(frame_cadastro, width=10)
entry_nota.grid(row=1, column=3, padx=5)

tk.Button(frame_cadastro, text="Adicionar", bg="#4CAF50", fg="white", command=adicionar_aluno).grid(
    row=2, column=0, columnspan=4, pady=5, sticky="we"
)

# --- Frame Filtro ---
frame_filtro = tk.LabelFrame(janela, text="Filtrar Alunos por Nota", padx=10, pady=10)
frame_filtro.pack(fill="x", padx=10, pady=5)

tk.Label(frame_filtro, text="Mostrar alunos com nota acima de:").grid(row=0, column=0)
entry_media = tk.Entry(frame_filtro, width=10)
entry_media.grid(row=0, column=1, padx=5)
tk.Button(frame_filtro, text="Filtrar", bg="#2196F3", fg="white", command=filtrar_notas).grid(row=0, column=2, padx=5)

# --- Tabela ---
colunas = ("Nome", "Idade", "Curso", "Nota Final")
tree = ttk.Treeview(janela, columns=colunas, show="headings")
for col in colunas:
    tree.heading(col, text=col)
tree.pack(fill="both", expand=True, padx=10, pady=10)

# --- Botões inferiores ---
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=5)

tk.Button(frame_botoes, text="Salvar CSV", bg="#4CAF50", fg="white", command=salvar_csv).grid(row=0, column=0, padx=10)
tk.Button(frame_botoes, text="Carregar CSV", bg="#FFC107", fg="black", command=carregar_csv).grid(row=0, column=1, padx=10)
tk.Button(frame_botoes, text="Exportar Filtrados", bg="#9C27B0", fg="white", command=exportar_filtrados).grid(row=0, column=2, padx=10)

# ===== Rodar a janela =====
janela.mainloop()
