import tkinter as tk
from tkinter import filedialog


def selecionar_pdf():
    root = tk.Tk()
    root.withdraw()  # esconde a janela principal

    caminho = filedialog.askopenfilename(
        title="Selecione o arquivo PDF",
        filetypes=[("Arquivos PDF", "*.pdf")]
    )

    return caminho