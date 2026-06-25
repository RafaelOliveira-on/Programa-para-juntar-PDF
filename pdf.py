from pypdf import PdfWriter # Reposável por criar o PDF final 
from tkinter import Tk, filedialog # Serve pra abrir as janelas do Windows e escolher onde salvar o arquivo

Tk().withdraw() # Inicia o tkinter, mas esconde a sua interface

# Permite abrir uma janela para escolher os PDF's
# Aqui a variável "arquivos" vai guardar o caminho dos PDF's escolhidos
arquivos = filedialog.askopenfilenames(
    title="Selecione os PDFs",
    filetypes=[("Arquivos PDF", "*.pdf")]
)



if arquivos:  # Essa parte verifica se você realmente escolheu algum PDF
    saida = filedialog.asksaveasfilename(   # Permite abrir outra janela para escolher
        title="Salvar PDF final",           # onde será salvo o PDF final
        defaultextension=".pdf",  # Faz com que o arquivo salvo tenha extensão ".pdf"
        filetypes=[("PDF", "*.pdf")]
    )

    if saida:  # Essa parte verifica se você realmente escolheu um local para salvar
        escritor = PdfWriter() # Cria um PDF vazio para colar os PDF's escolhidos

        for arquivo in arquivos:          # Para cada PDF escolhido
            escritor.append(arquivo)      # será adicionado ao PDF final em ordem

        escritor.write(saida)  # Grava o PDF final no local escolhido
                               # Vaiável "saida" tem o caminho escolhido para salvar
        escritor.close()   # Fecha o escritor de PDF e libera o arquivo

        print("PDF criado com sucesso!")