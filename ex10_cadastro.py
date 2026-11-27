import tkinter as tk
from tkinter import ttk, messagebox


def validar():
    nome = entrada_nome.get().strip()
    turma = combo_turma.get()
    periodo = var_periodo.get()

    if nome == "":
        messagebox.showwarning("Campo obrigatório", "Informe o nome completo do aluno.")
        return False
    if turma == "":
        messagebox.showwarning("Campo obrigatório", "Selecione a turma.")
        return False
    if periodo == "":
        messagebox.showwarning("Campo obrigatório", "Escolha o período (Manhã, Tarde ou Noite).")
        return False
    if not var_regras.get():
        messagebox.showwarning("Termos", "Você precisa marcar 'Li e aceito as regras'.")
        return False

    return True


def cadastrar():
    if not validar():
        return

    nome = entrada_nome.get().strip()
    turma = combo_turma.get()
    periodo = var_periodo.get()

    escolhidos = [area for area, var in interesses if var.get()]
    texto_interesses = ", ".join(escolhidos) if escolhidos else "Nenhum"

    resumo = (
        f"Aluno: {nome}\n"
        f"Turma: {turma}\n"
        f"Período: {periodo}\n"
        f"Interesses: {texto_interesses}"
    )
    messagebox.showinfo("Cadastro realizado!", resumo)

    # Extra: adiciona aluno cadastrado na Listbox
    lista_alunos.insert(tk.END, f"{nome} ({turma} - {periodo})")


def remover_aluno():
    # Extra: remove aluno selecionado da Listbox
    selecionado = lista_alunos.curselection()
    if not selecionado:
        messagebox.showinfo("Aviso", "Selecione um aluno na lista para remover.")
        return
    lista_alunos.delete(selecionado[0])


def limpar():
    entrada_nome.delete(0, tk.END)
    combo_turma.set("")
    var_periodo.set("")
    for _, var in interesses:
        var.set(False)
    var_regras.set(False)


def sair():
    if messagebox.askyesno("Sair", "Deseja fechar a ficha de cadastro?"):
        janela.destroy()


janela = tk.Tk()
janela.title("Ficha de Cadastro de Aluno")
janela.geometry("460x490")
janela.resizable(False, False)

# Variáveis de controle
var_periodo = tk.StringVar(value="")
var_regras = tk.BooleanVar(value=False)
interesses = [
    ("Programação", tk.BooleanVar()),
    ("Redes", tk.BooleanVar()),
    ("Design", tk.BooleanVar()),
]

# Formulário principal com grid
quadro_form = tk.Frame(janela)
quadro_form.pack(pady=10, padx=15, fill="x")

tk.Label(quadro_form, text="Nome completo:").grid(row=0, column=0, sticky="w", pady=5)
entrada_nome = tk.Entry(quadro_form, width=32)
entrada_nome.grid(row=0, column=1, columnspan=3, sticky="w", pady=5)

tk.Label(quadro_form, text="Turma:").grid(row=1, column=0, sticky="w", pady=5)
combo_turma = ttk.Combobox(quadro_form, values=["1MI", "1MA", "1ML"], state="readonly", width=15)
combo_turma.grid(row=1, column=1, sticky="w", pady=5)

tk.Label(quadro_form, text="Período:").grid(row=2, column=0, sticky="w", pady=5)
for col, turno in enumerate(["Manhã", "Tarde", "Noite"], start=1):
    tk.Radiobutton(quadro_form, text=turno, variable=var_periodo, value=turno).grid(row=2, column=col, sticky="w")

tk.Label(quadro_form, text="Interesses:").grid(row=3, column=0, sticky="w", pady=5)
for col, (area, var) in enumerate(interesses, start=1):
    tk.Checkbutton(quadro_form, text=area, variable=var).grid(row=3, column=col, sticky="w")

tk.Checkbutton(
    quadro_form, text="Li e aceito as regras", variable=var_regras, font=("Arial", 9, "bold")
).grid(row=4, column=0, columnspan=4, sticky="w", pady=10)

# Botões principais
quadro_botoes = tk.Frame(janela)
quadro_botoes.pack(pady=5)

tk.Button(quadro_botoes, text="Cadastrar", width=11, bg="#bbf7d0", command=cadastrar).grid(row=0, column=0, padx=5)
tk.Button(quadro_botoes, text="Limpar", width=11, command=limpar).grid(row=0, column=1, padx=5)
tk.Button(quadro_botoes, text="Sair", width=11, command=sair).grid(row=0, column=2, padx=5)

# Extra: Listbox de alunos cadastrados
tk.Label(janela, text="Alunos cadastrados:", font=("Arial", 10, "bold")).pack(pady=(12, 2))
lista_alunos = tk.Listbox(janela, width=52, height=6, exportselection=False)
lista_alunos.pack(pady=4)

tk.Button(janela, text="Remover selecionado", command=remover_aluno).pack(pady=5)

janela.mainloop()