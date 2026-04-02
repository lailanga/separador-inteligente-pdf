import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PyPDF2 import PdfReader, PdfWriter
import pdfplumber

from extractor import extrair_dados
from renamer import montar_nome


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Separador Inteligente de PDFs")
        self.root.geometry("600x500")

        self.pdf_path = ""
        self.output_path = ""

        self.campos_vars = {
            "empenho": tk.BooleanVar(value=True),
            "liquidacao": tk.BooleanVar(value=True),
            "comprovante": tk.BooleanVar(value=True),
        }

        self.template = tk.StringVar(
            value="Empenho_{empenho}_Liquidacao_{liquidacao}_Comp_{comprovante}.pdf"
        )

        self.build_ui()

    def build_ui(self):
        tk.Label(self.root, text="Arquivo PDF:").pack(anchor="w", padx=10)
        tk.Button(self.root, text="Selecionar PDF", command=self.select_pdf).pack(padx=10, pady=5)

        tk.Label(self.root, text="Pasta de saída:").pack(anchor="w", padx=10)
        tk.Button(self.root, text="Selecionar Pasta", command=self.select_output).pack(padx=10, pady=5)

        tk.Label(self.root, text="Campos para nome do arquivo:").pack(anchor="w", padx=10, pady=(10, 0))

        for campo, var in self.campos_vars.items():
            tk.Checkbutton(self.root, text=campo.capitalize(), variable=var).pack(anchor="w", padx=20)

        tk.Label(self.root, text="Template do nome:").pack(anchor="w", padx=10, pady=(10, 0))
        tk.Entry(self.root, textvariable=self.template, width=70).pack(padx=10, pady=5)

        tk.Button(self.root, text="Processar PDF", command=self.processar).pack(pady=15)

        self.log = tk.Text(self.root, height=10)
        self.log.pack(fill="both", expand=True, padx=10, pady=10)

    def log_msg(self, msg):
        self.log.insert(tk.END, msg + "\n")
        self.log.see(tk.END)

    def select_pdf(self):
        path = filedialog.askopenfilename(filetypes=[("PDF", "*.pdf")])
        if path:
            self.pdf_path = path
            self.log_msg(f"PDF selecionado: {path}")

    def select_output(self):
        path = filedialog.askdirectory()
        if path:
            self.output_path = path
            self.log_msg(f"Pasta selecionada: {path}")

    def processar(self):
        if not self.pdf_path or not self.output_path:
            messagebox.showerror("Erro", "Selecione o PDF e a pasta de saída.")
            return

        campos_ativos = [k for k, v in self.campos_vars.items() if v.get()]
        template = self.template.get()

        nome_base = os.path.splitext(os.path.basename(self.pdf_path))[0]
        pasta_saida = os.path.join(self.output_path, nome_base)
        os.makedirs(pasta_saida, exist_ok=True)

        reader = PdfReader(self.pdf_path)

        with pdfplumber.open(self.pdf_path) as pdf:
            total = len(pdf.pages)

            for i, pagina in enumerate(pdf.pages):
                try:
                    texto = pagina.extract_text()

                    if not texto:
                        self.log_msg(f"[WARN] Página {i+1} sem texto")
                        continue

                    texto = " ".join(texto.split())
                    dados = extrair_dados(texto, campos_ativos)

                    nome = montar_nome(template, dados)
                    caminho = os.path.join(pasta_saida, nome)

                    writer = PdfWriter()
                    writer.add_page(reader.pages[i])

                    with open(caminho, "wb") as f:
                        writer.write(f)

                    self.log_msg(f"[{i+1}/{total}] OK -> {nome}")

                except Exception as e:
                    self.log_msg(f"[ERRO] Página {i+1}: {str(e)}")

        messagebox.showinfo("Concluído", "Processamento finalizado!")