import fitz  # PyMuPDF
import pandas as pd
import re
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from datetime import datetime

def extrair_dados_pdf(pdf_path, pasta_destino):
    try:
        doc = fitz.open(pdf_path)
        full_text = ""
        for page in doc:
            full_text += page.get_text()

        pattern = re.compile(
            r"(Carteira Digital|Credenciador|Emissor|Facilitador de Pagamento)\s+([^\n]+?)\s+(\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2})"
        )
        matches = pattern.findall(full_text)

        if not matches:
            messagebox.showwarning("Aviso", "Nenhum dado correspondente encontrado no PDF.")
            return

        df = pd.DataFrame(matches, columns=["Perfil", "Razão Social", "CNPJ"])
        
        base_name = os.path.splitext(os.path.basename(pdf_path))[0]
        data_atual = datetime.now().strftime("%Y-%m-%d")  # Formato: AAAA-MM-DD

        excel_name = os.path.join(pasta_destino, f"{base_name}_{data_atual}.xlsx")
        csv_name = os.path.join(pasta_destino, f"{base_name}_{data_atual}.csv")


        df.to_excel(excel_name, index=False)
        df.to_csv(csv_name, index=False)

        messagebox.showinfo("Sucesso", f"Conversão concluída com sucesso!\nArquivos gerados:\n{excel_name}\n{csv_name}")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro ao processar o PDF:\n{str(e)}")

def selecionar_arquivo():
    file_path = filedialog.askopenfilename(filetypes=[("Arquivos PDF", "*.pdf")])
    if file_path:
        pasta_destino = filedialog.askdirectory(title="Selecione a pasta de destino")
        if pasta_destino:
            extrair_dados_pdf(file_path, pasta_destino)

def iniciar_interface():
    root = tk.Tk()
    root.title("Conversor de PDF para Excel/CSV - Criado por Arlan")
    root.geometry("500x200")

    label = tk.Label(root, text="Selecione um arquivo PDF para converter:", font=("Arial", 12))
    label.pack(pady=20)

    btn = tk.Button(root, text="Selecionar PDF", command=selecionar_arquivo,
                    font=("Arial", 12), bg="#4CAF50", fg="white")
    btn.pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    iniciar_interface()
