import tkinter as tk
from tkinter import messagebox

# Credenciais fixas para estudo
USUARIO_CORRETO = "aluno"
SENHA_CORRETA = "1234"
tentativas_erradas = 0


def entrar():
    global tentativas_erradas
    usuario = entrada_usuario.get().strip()
    senha = entrada_senha.get()

    # 1. Verifica campos vazios primeiro
    if usuario == "" or senha == "":
        messagebox.showwarning("Atenção", "Preencha todos os campos")
        return

    # 2. Compara com os dados corretos
    if usuario == USUARIO_CORRETO and senha == SENHA_CORRETA:
        messagebox.showinfo("Sucesso", f"Bem-vindo(a), {usuario}!")
        tentativas_erradas = 0
    else:
        # Extra: conta erros e fecha na 3ª tentativa
        tentativas_erradas += 1
        if tentativas_erradas >= 3:
            messagebox.showerror("Bloqueado", "3 tentativas incorretas. O programa será fechado.")
            janela.destroy()
        else:
            messagebox.showerror(
                "Erro",
                f"Usuário ou senha incorretos ({tentativas_erradas}/3 tentativas)",
            )


def limpar():
    entrada_usuario.delete(0, tk.END)
    entrada_senha.delete(0, tk.END)


janela = tk.Tk()
janela.title("Tela de Login")
janela.geometry("320x180")

tk.Label(janela, text="Usuário:").grid(row=0, column=0, padx=10, pady=12, sticky="e")
entrada_usuario = tk.Entry(janela)
entrada_usuario.grid(row=0, column=1, padx=10, pady=12)

tk.Label(janela, text="Senha:").grid(row=1, column=0, padx=10, pady=8, sticky="e")
entrada_senha = tk.Entry(janela, show="*") # Oculta a senha
entrada_senha.grid(row=1, column=1, padx=10, pady=8)

tk.Button(janela, text="Entrar", width=10, command=entrar).grid(row=2, column=0, pady=15)
tk.Button(janela, text="Limpar", width=10, command=limpar).grid(row=2, column=1, pady=15)

janela.mainloop()

