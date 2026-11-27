import tkinter as tk
from tkinter import messagebox


def calcular_total():
    total = 0.0
    if var_hamburguer.get():
        total += 18.00
    if var_batata.get():
        total += 10.00
    if var_refri.get():
        total += 6.00
    if var_suco.get():
        total += 7.00

    if total == 0:
        messagebox.showwarning("Pedido vazio", "Selecione pelo menos um item do cardápio.")
        return

    # Extra: acréscimo de 10% de gorjeta
    if var_gorjeta.get():
        total *= 1.10

    valor_formatado = f"{total:.2f}".replace(".", ",")
    label_total.config(text=f"Total: R$ {valor_formatado}")


def novo_pedido():
    var_hamburguer.set(False)
    var_batata.set(False)
    var_refri.set(False)
    var_suco.set(False)
    var_gorjeta.set(False)
    label_total.config(text="")


janela = tk.Tk()
janela.title("Pedido de Lanchonete")
janela.geometry("320x310")

# Variáveis de controle dos Checkbuttons
var_hamburguer = tk.BooleanVar()
var_batata = tk.BooleanVar()
var_refri = tk.BooleanVar()
var_suco = tk.BooleanVar()
var_gorjeta = tk.BooleanVar()

tk.Label(janela, text="Cardápio", font=("Arial", 14, "bold")).pack(pady=10)

quadro_itens = tk.Frame(janela)
quadro_itens.pack(anchor="w", padx=30)

tk.Checkbutton(quadro_itens, text="Hambúrguer — R$ 18,00", variable=var_hamburguer).pack(anchor="w")
tk.Checkbutton(quadro_itens, text="Batata frita — R$ 10,00", variable=var_batata).pack(anchor="w")
tk.Checkbutton(quadro_itens, text="Refrigerante — R$ 6,00", variable=var_refri).pack(anchor="w")
tk.Checkbutton(quadro_itens, text="Suco — R$ 7,00", variable=var_suco).pack(anchor="w")
tk.Checkbutton(quadro_itens, text="Adicionar gorjeta de 10%", variable=var_gorjeta, fg="darkgreen").pack(anchor="w", pady=(8, 0))

quadro_botoes = tk.Frame(janela)
quadro_botoes.pack(pady=15)

tk.Button(quadro_botoes, text="Calcular total", command=calcular_total).grid(row=0, column=0, padx=6)
tk.Button(quadro_botoes, text="Novo pedido", command=novo_pedido).grid(row=0, column=1, padx=6)

label_total = tk.Label(janela, text="", font=("Arial", 14, "bold"), fg="blue")
label_total.pack(pady=5)

janela.mainloop()