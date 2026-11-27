import tkinter as tk
from tkinter import messagebox


def contar_palavras():
    conteudo = area_texto.get("1.0", "end-1c")
    if conteudo.strip() == "":
        messagebox.showwarning("Aviso", "Não há nada escrito no bloco de notas.")
        return

    qtd_palavras = len(conteudo.split())
    qtd_caracteres = len(conteudo)

    # Extra: atualiza o Label inferior de caracteres
    label_caracteres.config(text=f"Caracteres: {qtd_caracteres}")
    messagebox.showinfo(
        "Estatísticas do texto",
        f"Palavras: {qtd_palavras}\nCaracteres: {qtd_caracteres}",
    )


def converter_maiusculas():
    conteudo = area_texto.get("1.0", "end-1c")
    if conteudo.strip() == "":
        messagebox.showwarning("Aviso", "Não há nada escrito para converter.")
        return

    area_texto.delete("1.0", tk.END)
    area_texto.insert("1.0", conteudo.upper())


def limpar_texto():
    if messagebox.askyesno("Limpar", "Deseja apagar todo o texto?"):
        area_texto.delete("1.0", tk.END)
        label_caracteres.config(text="Caracteres: 0")


def sair():
    if messagebox.askyesno("Sair", "Deseja realmente fechar o bloco de notas?"):
        janela.destroy()


janela = tk.Tk()
janela.title("Bloco de Notas Simples")
janela.geometry("460x330")

area_texto = tk.Text(janela, width=50, height=12, font=("Arial", 11))
area_texto.pack(padx=12, pady=10)

quadro_botoes = tk.Frame(janela)
quadro_botoes.pack(pady=5)

tk.Button(quadro_botoes, text="Contar palavras", command=contar_palavras).grid(row=0, column=0, padx=5)
tk.Button(quadro_botoes, text="Maiúsculas", command=converter_maiusculas).grid(row=0, column=1, padx=5)
tk.Button(quadro_botoes, text="Limpar", command=limpar_texto).grid(row=0, column=2, padx=5)
tk.Button(quadro_botoes, text="Sair", command=sair).grid(row=0, column=3, padx=5)

label_caracteres = tk.Label(janela, text="Caracteres: 0", fg="gray")
label_caracteres.pack(pady=6)

janela.mainloop()