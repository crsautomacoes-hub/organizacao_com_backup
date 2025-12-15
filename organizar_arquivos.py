from pathlib import Path
import shutil
import datetime
import os

# Define o diretório atual, onde se encontram os arquivos
diretorio_atual = Path(__file__).parent

# Define o diretório onde estão os arquivos
diretorio_arquivos = diretorio_atual / 'arquivos_desafio'

# Define para onde os arquivos serão enviados e organizados
diretorio_organizado = diretorio_atual / 'arquivos_organizados'
diretorio_organizado.mkdir(exist_ok=True)

# Itera sobre cada arquivo
for arquivo in diretorio_arquivos.glob('*'):
    if arquivo.is_file: #verifica se é um arquivo
        extensao_arquivo = arquivo.suffix.replace('.', '') # Captura a extensão do arquivo sem o ponto
        pasta_extensão = diretorio_organizado / extensao_arquivo # Define a pasta por extensão
        pasta_extensão.mkdir(exist_ok=True) # Cria a pasta caso ela não exista
        shutil.copy(diretorio_arquivos / arquivo, diretorio_organizado / pasta_extensão) # Copia os arquivos da pasta atual para a pasta destino

# Adiocionar backup dos arquivos
