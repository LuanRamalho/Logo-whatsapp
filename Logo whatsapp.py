import matplotlib.pyplot as plt
from PIL import Image
import requests
from io import BytesIO

# URL de exemplo de uma imagem (pode precisar ser atualizada)
# Substitua este link pelo link direto de uma imagem do logo desejado
url_logo = "https://img.freepik.com/vetores-premium/logotipo-moderno-do-whatsapp-verde-e-branco-perfeito-para-midias-sociais_874723-459.jpg?semt=ais_hybrid&w=740&q=80" 

try:
    # 1. Faz o download do conteúdo da imagem usando a biblioteca requests
    print(f"Baixando imagem de: {url_logo}")
    response = requests.get(url_logo)
    response.raise_for_status() # Lança um erro para códigos de status HTTP ruins (4xx ou 5xx)

    # 2. Abre a imagem usando a biblioteca Pillow (PIL) a partir do conteúdo binário
    img = Image.open(BytesIO(response.content))
    print("Imagem baixada e aberta com sucesso.")
    
    # 3. Exibe a imagem usando Matplotlib
    
    # Cria uma figura e um eixo (subplot)
    fig, ax = plt.subplots()
    
    # Exibe a imagem no eixo. A função `imshow` espera um array NumPy, 
    # que a Pillow fornece de forma transparente.
    ax.imshow(img)
    
    # Remove os eixos e ticks para uma visualização limpa do logo
    ax.axis('off') 
    
    # Define o título da figura
    plt.title("Logo do Whatsapp")
    
    # Exibe a figura
    plt.show()

except requests.exceptions.RequestException as e:
    print(f"Erro ao baixar a imagem: Verifique o URL ou sua conexão de internet.")
    print(f"Detalhes do erro: {e}")
except Exception as e:
    print(f"Ocorreu um erro: {e}")