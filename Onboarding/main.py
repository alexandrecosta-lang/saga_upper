import webview  # pip install pywebview
import os


def carregar_html(index_html: str) -> str | None: # retorna o caminho absoluto do arquivo HTML se ele existir, caso contrário retorna None
    caminho = os.path.abspath(index_html) # obtém o caminho absoluto do arquivo HTML

    if os.path.isfile(caminho): # verifica se o arquivo existe
        return caminho # retorna o caminho absoluto do arquivo HTML

    return None # retorna None se o arquivo HTML não existir

def exibir_html(caminho: str) -> None:
    janela = webview.create_window(
                 title="Onboarding UPPER",
                 url=f"file://{caminho}",# define a URL do arquivo HTML a ser exibido na janela  
                 width=800,# define a largura e altura da janela
                 height=600,# define a largura e altura da janela
                resizable=True,# permite redimensionar a janela
                 fullscreen=False,# permite redimensionar a janela, mas não permite que ela seja exibida em tela cheia
     )

def main() -> int:
    caminho = carregar_html("index.html") # carrega o arquivo HTML e obtém o caminho absoluto

    if caminho is None: # verifica se o arquivo HTML foi carregado com sucesso
        print("Arquivo HTML não encontrado.") # exibe uma mensagem de erro se o arquivo HTML não for encontrado
        return 1 # retorna um código de erro
    
    exibir_html(caminho) # exibe o arquivo HTML na janela

    webview.start() # inicia a aplicação webview
    
    return 0 # retorna um código de sucesso 

if __name__ == "__main__":
    exit(main()) # chama a função main e encerra o programa com o código de retorno apropriado
