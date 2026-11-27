import tkinter as tk
from tkinter import messagebox


def ler_numeros():
    try:
        n1 = float(entrada_num1.get().replace(",", "."))
        n2 = float(entrada_num2.get().replace(",", "."))
        return n1, n2
    except ValueError:
        messagebox.showerror("Erro de entrada", "Preencha ambos os campos com números válidos.")
        return None


def calcular(operacao):
    numeros = ler_numeros()
    if numeros is None:
        return

    n1, n2 = numeros

    if operacao == "+":
        res = n1 + n2
    elif operacao == "-":
        res = n1 - n2
    elif operacao == "x":
        res = n1 * n2
    elif operacao == "÷":
        if n2 == 0:
            messagebox.showwarning("Divisão por zero", "Não é possível dividir por zero!")
            return
        res = n1 / n2
    elif operacao == "**":
        res = n1 ** n2

    label_resultado.config(text=f"Resultado: {res:g}")
    # Extra: guarda o histórico da última conta
    label_historico.config(text=f"Última conta: {n1:g} {operacao} {n2:g} = {res:g}")


def limpar():
    entrada_num1.delete(0, tk.END)
    entrada_num2.delete(0, tk.END)
    label_resultado.config(text="Resultado: ")
    label_historico.config(text="")


janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("340x270")

# Frame 1: Entradas com grid
quadro_entradas = tk.Frame(janela)
quadro_entradas.pack(pady=12)

tk.Label(quadro_entradas, text="Número 1:").grid(row=0, column=0, padx=8, pady=5)
entrada_num1 = tk.Entry(quadro_entradas, width=16)
entrada_num1.grid(row=0, column=1, padx=8, pady=5)

tk.Label(quadro_entradas, text="Número 2:").grid(row=1, column=0, padx=8, pady=5)
entrada_num2 = tk.Entry(quadro_entradas, width=16)
entrada_num2.grid(row=1, column=1, padx=8, pady=5)

# Frame 2: Botões de operação com grid (incluindo Extra: potência **)
quadro_botoes = tk.Frame(janela)
quadro_botoes.pack(pady=8)

operacoes = ["+", "-", "x", "÷", "**"]
for col, op in enumerate(operacoes):
    tk.Button(
        quadro_botoes, text=op, width=4, font=("Arial", 11, "bold"),
        command=lambda simb=op: calcular(simb)
    ).grid(row=0, column=col, padx=4)

# Frame 3: Resultado e botão Limpar com pack
quadro_resultado = tk.Frame(janela)
quadro_resultado.pack(pady=10)

label_resultado = tk.Label(quadro_resultado, text="Resultado: ", font=("Arial", 13, "bold"), fg="blue")
label_resultado.pack()

label_historico = tk.Label(quadro_resultado, text="", font=("Arial", 9), fg="gray")
label_historico.pack(pady=2)

tk.Button(quadro_resultado, text="Limpar", width=12, command=limpar).pack(pady=8)

janela.mainloop()