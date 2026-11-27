import tkinter as tk


def aplicar_visual():
    cor_atual = var_cor.get()
    tam_atual = var_tamanho.get()
    estilo_fonte = ("Arial", tam_atual, "bold") if var_negrito.get() else ("Arial", tam_atual)

    # Atualiza fundo da janela e dos componentes
    janela.config(bg=cor_atual)
    quadro_opcoes.config(bg=cor_atual)
    label_exemplo.config(bg=cor_atual, font=estilo_fonte)
    label_status.config(bg=cor_atual, text=f"Cor: {cor_atual} | Letra: {tam_atual}")


def restaurar():
    var_cor.set("lightblue")
    var_tamanho.set(16)
    var_negrito.set(False)
    aplicar_visual()


janela = tk.Tk()
janela.title("Mudando o Visual")
janela.geometry("420x320")

# Variáveis iniciais
var_cor = tk.StringVar(value="lightblue")
var_tamanho = tk.IntVar(value=16)
var_negrito = tk.BooleanVar(value=False)

label_exemplo = tk.Label(janela, text="Este é o meu texto", font=("Arial", 16))
label_exemplo.pack(pady=20)

quadro_opcoes = tk.Frame(janela)
quadro_opcoes.pack(pady=5)

# Coluna 0: Cores
tk.Label(quadro_opcoes, text="Cor de fundo:", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=20)
cores = [
    ("Azul claro", "lightblue"),
    ("Verde claro", "lightgreen"),
    ("Amarelo", "lightyellow"),
    ("Rosa", "pink"),
]
for i, (nome, valor) in enumerate(cores, start=1):
    tk.Radiobutton(
        quadro_opcoes, text=nome, variable=var_cor, value=valor, command=aplicar_visual
    ).grid(row=i, column=0, sticky="w", padx=20)

# Coluna 1: Tamanhos + Extra (Negrito)
tk.Label(quadro_opcoes, text="Tamanho da letra:", font=("Arial", 10, "bold")).grid(row=0, column=1, padx=20)
tamanhos = [("Pequena (12)", 12), ("Média (16)", 16), ("Grande (22)", 22)]
for i, (nome, valor) in enumerate(tamanhos, start=1):
    tk.Radiobutton(
        quadro_opcoes, text=nome, variable=var_tamanho, value=valor, command=aplicar_visual
    ).grid(row=i, column=1, sticky="w", padx=20)

tk.Checkbutton(
    quadro_opcoes, text="Negrito", variable=var_negrito, command=aplicar_visual
).grid(row=4, column=1, sticky="w", padx=20)

label_status = tk.Label(janela, text="", font=("Arial", 10))
label_status.pack(pady=10)

tk.Button(janela, text="Restaurar", command=restaurar).pack(pady=5)

# Aplica o visual inicial logo ao abrir
aplicar_visual()
janela.mainloop()
