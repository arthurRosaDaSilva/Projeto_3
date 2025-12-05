import os
import flet as ft

def main(page: ft.Page):
    page.title = "PROJETINHO DOS CRIAS"
    page.theme_mode = "dark"
    
    # Função para criar pastas
    def criar_pasta(e):
        global pasta
        pasta = texto_recebido.value
        try:
            os.mkdir(pasta)
            informativo.value = f"Pasta criada: '{pasta}'"
        except FileExistsError:
            informativo.value = f"A pasta '{pasta}' já existe."
        page.update()
   
    # Função para criar arquivos
    def criar_arquivo(e):
        texto = texto_recebido.value
        try:
            open(f"{pasta}\{texto_recebido.value}", "w").close()
            informativo.value = f"Arquivo criado: '{texto}'"
        except Exception as erro:
            informativo.value = 
    
    
    def criar_arquivo(e):
        texto = texto_recebido.value
        with open(f"{pasta}\{texto}", "w") as arq:
                arq.write("Conteúdo gerado por Python\n")
                informativo.value = f"{texto} criado com sucesso!"
    
    def deletar_arquivo(e):
        os.rmdir(texto_recebido.value)
        
    def listar_arquivos():
        arquivos = os.listdir("SANTANA")
        for item in arquivos:
            informativo.value = item
            print(item)
   

    def renomear_arquivo(e):
        os.rename(texto_recebido.value, texto_recebido2.value)
    
    page.update()

    # Campos e botões
    texto_recebido = ft.TextField(label="Escreva o nome do arquivo/pasta...")
    texto_recebido2 = ft.TextField(label="Escreva o nome do arquivo/pasta...")
    botao_pasta = ft.ElevatedButton("CRIAR PASTA", bgcolor="PURPLE", color="WH0ITE", width=200, on_click=criar_pasta)
    botao_arquivo = ft.ElevatedButton("CRIAR ARQUIVO", bgcolor="PURPLE", color="WHITE", width=200, on_click=criar_arquivo)
    botao_apagar = ft.ElevatedButton("APAGAR O ARQUIVO", bgcolor="#319131", color="BLACK", width=200, on_click=deletar_arquivo)
    botao_listar = ft.ElevatedButton("LISTAR ARQUIVOS", bgcolor="#319131", color="BLACK", width=200, on_click=listar_arquivos)
    botao_renomear = ft.ElevatedButton("RENOMEAR ARQUIVO", bgcolor="#319131", color="BLACK", width=200, on_click=renomear_arquivo)
    informativo = ft.Text("", size=20, color="white")

    # Layout
    page.add(
        ft.Row([botao_renomear], alignment="center"),
        ft.Row([botao_pasta, botao_arquivo], alignment="center"),
        ft.Row([informativo], alignment="center"),
        ft.Row([botao_apagar], alignment="center"),
        ft.Row([botao_listar], alignment="center"),
        ft.Row([texto_recebido], alignment="center"),
        ft.Row([texto_recebido2], alignment="center"),
        
    )


ft.app(target=main)
