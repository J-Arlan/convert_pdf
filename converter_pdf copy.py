import fitz  # PyMuPDF
import pandas as pd
import re

# Abrir o PDF
pdf_path = "Lista_Participantes_Visa_do_Brasil.pdf"
doc = fitz.open(pdf_path)

# Extrair texto de todas as páginas
full_text = ""
for page in doc:
    full_text += page.get_text()

# Expressão regular para capturar Perfil, Razão Social e CNPJ
pattern = re.compile(
    r"(Carteira Digital|Credenciador|Emissor|Facilitador de Pagamento)\s+([^\n]+?)\s+(\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2})"
)

# Encontrar todas as correspondências
matches = pattern.findall(full_text)

# Criar DataFrame
df = pd.DataFrame(matches, columns=["Perfil", "Razão Social", "CNPJ"])

# Salvar em Excel e CSV
df.to_excel("Lista_Participantes_Reprocessado.xlsx", index=False)
# df.to_csv("Lista_Participantes_Reprocessado.csv", index=False)

print("Conversão concluída com sucesso. Arquivos gerados: Excel e CSV.")

