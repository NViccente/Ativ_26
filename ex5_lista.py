import tkinter as tk
from tkinter import messagebox


def atualizar_total():
    label_total.config(text=f"Itens: {lista_compras.size()}")


def adicionar_item():
    item = entrada_item.get().strip()
    if item == "":
        messagebox.showwarning("Aviso", "Digite o nome de um item antes de adicionar.")
        return

    # Extra: impede itens repetidos (ignorando maiúsculas/minúsculas)
    itens_atuais = [i.lower() for i in lista_compras.get(0, tk.END)]
    if item.lower() in itens_atuais:
        messagebox.showwarning("Duplicado", "Este item já está na lista!")
        return

    lista_compras.insert(tk.END, item)
    entrada_item.delete(0, tk.END)
    atualizar_total()


def remover_selecionado():
    selecionado = lista_compras.curselection()
    if not selecionado:
        messagebox.showinfo("Aviso", "Selecione um item na lista para remover.")
        return

    lista_compras.delete(selecionado[0])
    atualizar_total()


def limpar_lista():
    if lista_compras.size() == 0:
        return
    if messagebox.askyesno("Confirmar", "Deseja apagar todos os itens?"):
        lista_compras.delete(0, tk.END)
        atualizar_total()


janela = tk.Tk()
janela.title("Lista de Compras")
janela.geometry("340x360")

tk.Label(janela, text="Novo item:").pack(pady=(10, 2))
entrada_item = tk.Entry(janela, width=30)
entrada_item.pack(pady=4)

tk.Button(janela, text="Adicionar", width=15, command=adicionar_item).pack(pady=5)

lista_compras = tk.Listbox(janela, width=35, height=10, exportselection=False)
lista_compras.pack(pady=8)

quadro_acoes = tk.Frame(janela)
quadro_acoes.pack(pady=5)

tk.Button(quadro_acoes, text="Remover selecionado", command=remover_selecionado).grid(row=0, column=0, padx=5)
tk.Button(quadro_acoes, text="Limpar lista", command=limpar_lista).grid(row=0, column=1, padx=5)

label_total = tk.Label(janela, text="Itens: 0", font=("Arial", 11, "bold"))
label_total.pack(pady=8)

janela.mainloop()