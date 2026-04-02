# 📄 Separador Inteligente de PDFs

[Baixar executável](https://github.com/lailanga/separador-inteligente-pdf/releases)

![Interface do sistema](assets/screenshot.png)

Automatize a separação e organização de comprovantes em PDF em segundos.

---

## 🚀 O que essa ferramenta faz

- Separa automaticamente cada página de um PDF  
- Extrai informações do documento  
- Renomeia os arquivos de forma padronizada  

### Exemplo de saída

Empenho_123_Liquidacao_456_Comprovante_789.pdf

---

## 💡 Problema que resolve

Separar e renomear comprovantes manualmente:

- é lento  
- repetitivo  
- sujeito a erro  

Essa ferramenta elimina esse trabalho operacional e reduz falhas, principalmente em rotinas com grande volume de documentos.

---

## ⚙️ Como usar (versão executável)

1. Baixe o arquivo `.exe` na aba **Releases**
2. Execute o programa
3. Selecione o PDF
4. Escolha a pasta de saída
5. Aguarde o processamento

Os arquivos serão gerados automaticamente e organizados por documento.

---

## 🧠 Como funciona

O sistema lê o conteúdo do PDF e identifica padrões como:

- Número do Empenho  
- Número da Liquidação  
- Número do Comprovante  

Esses dados são usados para montar o nome dos arquivos automaticamente.

---

## 🛠 Tecnologias utilizadas

- Python  
- PyPDF2  
- pdfplumber  
- Tkinter (interface gráfica)  

---

## 📁 Estrutura do projeto

    src/
    ├── main.py
    ├── ui.py
    ├── extractor.py
    └── renamer.py

---

## ⚠️ Observações importantes

- O PDF precisa conter texto selecionável  
- PDFs escaneados (imagem) não funcionam sem OCR  
- O funcionamento depende do padrão do documento  

---

## 🔮 Melhorias futuras

- Suporte a OCR (PDF escaneado)  
- Preview dos nomes antes de gerar  
- Interface mais avançada  
- Versão web (SaaS)  

---

## 📌 Status

Projeto funcional em evolução, com foco em automação de tarefas operacionais.

---

## 📬 Contato

Caso queira adaptar essa solução para seu fluxo de trabalho, entre em contato.