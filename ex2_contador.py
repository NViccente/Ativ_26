import tkinter as tk

from tkinter import messagebox

# Variável global para guardar a contagem
contador = 0


def atualizar_tela():
    # Muda a cor para vermelho a partir de 10 e preto abaixo disso
    cor = "red" if contador >= 10 else "black"
    label_numero.config(text=str(contador), fg=cor)


def somar():
    global contador
    contador += 1
    atualizar_tela()
    if contador == 10:
        messagebox.showinfo("Meta atingida!", "Você chegou a 10!")


def subtrair():
    # Extra: diminui 1 sem deixar ficar negativo
    global contador
    if contador > 0:
        contador -= 1
        atualizar_tela()


def zerar():
    global contador
    contador = 0
    atualizar_tela()


janela = tk.Tk()
janela.title("Contador de cliques")
janela.geometry("300x220")

label_numero = tk.Label(janela, text="0", font=("Arial", 48, "bold"), fg="black")
label_numero.pack(pady=15)

# Frame para organizar os botões lado a lado sem misturar pack e grid na janela
quadro_botoes = tk.Frame(janela)
quadro_botoes.pack(pady=10)

tk.Button(quadro_botoes, text="-1", width=6, command=subtrair).grid(row=0, column=0, padx=5)
tk.Button(quadro_botoes, text="+1", width=6, command=somar).grid(row=0, column=1, padx=5)
tk.Button(quadro_botoes, text="Zerar", width=6, command=zerar).grid(row=0, column=2, padx=5)

janela.mainloop()
