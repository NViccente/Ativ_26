import tkinter as tk
from tkinter import messagebox


def celsius_para_fahrenheit():
    try:
        # Aceita vírgula ou ponto decimal
        celsius = float(entrada_temp.get().replace(",", "."))
    except ValueError:
        messagebox.showerror("Erro", "Digite um valor numérico válido!")
        return

    fahrenheit = celsius * 9 / 5 + 32
    label_resultado.config(text=f"{celsius:.1f} °C = {fahrenheit:.1f} °F")


def fahrenheit_para_celsius():
    # Extra: conversão inversa
    try:
        fahrenheit = float(entrada_temp.get().replace(",", "."))
    except ValueError:
        messagebox.showerror("Erro", "Digite um valor numérico válido!")
        return

    celsius = (fahrenheit - 32) * 5 / 9
    label_resultado.config(text=f"{fahrenheit:.1f} °F = {celsius:.1f} °C")


def limpar():
    entrada_temp.delete(0, tk.END)
    label_resultado.config(text="")


janela = tk.Tk()
janela.title("Conversor de Temperatura")
janela.geometry("380x200")

tk.Label(janela, text="Temperatura:").grid(row=0, column=0, padx=10, pady=15)
entrada_temp = tk.Entry(janela, width=18)
entrada_temp.grid(row=0, column=1, columnspan=2, padx=10, pady=15)

tk.Button(janela, text="C° → F°", command=celsius_para_fahrenheit).grid(row=1, column=0, padx=5, pady=5)
tk.Button(janela, text="F° → C°", command=fahrenheit_para_celsius).grid(row=1, column=1, padx=5, pady=5)
tk.Button(janela, text="Limpar", command=limpar).grid(row=1, column=2, padx=5, pady=5)

label_resultado = tk.Label(janela, text="", font=("Arial", 14, "bold"), fg="blue")
label_resultado.grid(row=2, column=0, columnspan=3, pady=20)

janela.mainloop()