import tkinter as tk

janela=tk.Tk()
janela.title("Cartão de visita")
janela.geometry("360x200")

texto= tk.Label (janela, text="Thifany Felicio de Carvalho", font=("Sitka Display Semibold", 22, "bold"), fg="red").pack(pady=40)
texto=tk.Label (janela, text="Informatica   Etec Alberto Santos Dumont", font=("Arial", 12, "bold"), fg="red").pack()


janela.mainloop()
