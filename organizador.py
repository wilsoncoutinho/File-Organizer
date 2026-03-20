import json
import logging
import shutil
from pathlib import Path

# ---------------------------------------------------------
# 1. CONFIGURAÇÃO DE LOGS
# ---------------------------------------------------------
# Configura o sistema de logs para registrar as ações em um arquivo "organizador.log".
# Isso é fundamental para rastreabilidade: saber o que foi movido, quando e se houve erros.
logging.basicConfig(
    filename='organizador.log',
    level=logging.INFO, # Registra informações gerais e erros
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# ---------------------------------------------------------
# 2. FUNÇÕES AUXILIARES
# ---------------------------------------------------------
def carregar_configuracao(caminho_config="config.json"):
    """Lê o arquivo JSON e retorna um dicionário com as regras."""
    try:
        # Usamos 'with' para garantir que o arquivo seja fechado automaticamente após a leitura
        with open(caminho_config, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        logging.error("Arquivo de configuração não encontrado.")
        print("Erro: Crie um arquivo config.json na mesma pasta.")
        return None
    except json.JSONDecodeError:
        logging.error("Erro ao ler o formato JSON. Verifique a sintaxe.")
        return None

def gerar_nome_unico(caminho_destino):
    """
    Trata o 'Edge Case' de arquivos duplicados.
    Se um arquivo 'relatorio.pdf' já existir no destino, ele renomeia o novo
    para 'relatorio (1).pdf', 'relatorio (2).pdf', etc., evitando sobrescrever dados.
    """
    if not caminho_destino.exists():
        return caminho_destino
    
    contador = 1
    # suffix pega a extensão (.pdf), stem pega o nome sem a extensão (relatorio)
    while True:
        novo_nome = f"{caminho_destino.stem} ({contador}){caminho_destino.suffix}"
        novo_caminho = caminho_destino.parent / novo_nome
        
        if not novo_caminho.exists():
            return novo_caminho
        contador += 1

# ---------------------------------------------------------
# 3. LÓGICA PRINCIPAL
# ---------------------------------------------------------
def organizar_arquivos():
    config = carregar_configuracao()
    if not config:
        return # Interrompe se não houver configuração

    pasta_origem = Path(config["origem"])
    regras = config["regras"]

    # Inverte o dicionário de regras para facilitar a busca rápida:
    # Transforma {"Documentos": [".pdf"]} em {".pdf": "Documentos"}
    mapa_extensoes = {}
    for pasta_destino, extensoes in regras.items():
        for ext in extensoes:
            mapa_extensoes[ext.lower()] = pasta_destino

    if not pasta_origem.exists():
        logging.error(f"A pasta de origem não existe: {pasta_origem}")
        return

    logging.info(f"Iniciando organização na pasta: {pasta_origem}")

    # Itera sobre todos os itens na pasta de origem
    for item in pasta_origem.iterdir():
        # Ignora se for um diretório (só queremos mover arquivos)
        if item.is_dir():
            continue

        # Extrai a extensão do arquivo e converte para minúsculo para padronizar
        extensao = item.suffix.lower()
        
        # Se a extensão não estiver mapeada, ignora o arquivo
        if extensao not in mapa_extensoes:
            logging.info(f"IGNORADO: '{item.name}' - extensão não mapeada")
            continue
        
        # Define a pasta destino baseada no mapa
        nome_pasta_destino = mapa_extensoes[extensao]
        
        # Cria o objeto de caminho completo para a pasta destino
        caminho_pasta_destino = pasta_origem / nome_pasta_destino

        # Cria a pasta de destino caso ela ainda não exista (Edge Case: Pastas ausentes)
        # parents=True permite criar subpastas, exist_ok=True não dá erro se já existir
        caminho_pasta_destino.mkdir(parents=True, exist_ok=True)

        caminho_final = caminho_pasta_destino / item.name
        
        # Garante que não vamos sobrescrever um arquivo existente (Edge Case: Duplicatas)
        caminho_final = gerar_nome_unico(caminho_final)

        try:
            # Move o arquivo efetivamente
            shutil.move(str(item), str(caminho_final))
            logging.info(f"MOVIDO: '{item.name}' -> '{caminho_final.relative_to(pasta_origem)}'")
            
        except PermissionError:
            # Edge Case: O arquivo está aberto em outro programa ou o script não tem permissão
            logging.error(f"FALHA (Permissão): Não foi possível mover '{item.name}'. O arquivo pode estar aberto.")
        except Exception as e:
            # Captura qualquer outro erro inesperado do SO
            logging.error(f"ERRO INESPERADO ao mover '{item.name}': {e}")

    logging.info("Organização concluída.\n" + "-"*40)
    print("Concluído! Verifique o arquivo organizador.log para detalhes.")

# Ponto de entrada do script
if __name__ == "__main__":
    organizar_arquivos()