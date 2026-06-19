import psutil
import platform
import os
import datetime
import time

# Conjunto global para armazenar os usuários atualmente conectados
usuarios_atuais = set()

def manter_ultimos_arquivos(diretorio=r"C:\\script\\logs\\AcessosServidores\\TXTs\\", manter_ultimos_n=120):
    # Listar todos os arquivos no diretório
    arquivos = os.listdir(diretorio)

    # Criar uma lista de tuplas contendo o nome do arquivo e sua data de criação
    arquivos_com_data = []
    for arquivo in arquivos:
        caminho_completo = os.path.join(diretorio, arquivo)
        data_criacao = datetime.datetime.fromtimestamp(os.path.getctime(caminho_completo))
        arquivos_com_data.append((arquivo, data_criacao))

    # Ordenar a lista de arquivos com base na data de criação (do mais antigo para o mais recente)
    arquivos_com_data.sort(key=lambda x: x[1])

    # Manter apenas os últimos 'manter_ultimos_n' arquivos
    arquivos_a_manter = arquivos_com_data[-manter_ultimos_n:]

    # Remover os arquivos que não estão na lista 'arquivos_a_manter'
    for arquivo, _ in arquivos_com_data:
        if (arquivo, _) not in arquivos_a_manter:
            caminho_completo = os.path.join(diretorio, arquivo)
            os.remove(caminho_completo)

def verificar_e_criar_diretorio_pai():
    # Obtém o caminho do diretório pai
    diretorio_pai = os.path.dirname(r"C:\\script\\logs\\AcessosServidores\\TXTs\\")

    # Verifica se o diretório pai existe
    if not os.path.exists(diretorio_pai):
        try:
            # Cria o diretório pai se não existir
            os.makedirs(diretorio_pai)
            print(f'Diretório pai "{diretorio_pai}" criado com sucesso.')
        except OSError as e:
            print(f'Erro ao criar o diretório pai "{diretorio_pai}": {e}')


def limpar_tela():
    # [Código anterior...]
    if os.name == 'posix':
        # Para sistemas Unix/Linux (macOS incluído)
        os.system('clear')
    elif os.name == 'nt':
        # Para sistemas Windows
        os.system('cls')
    else:
        # Se o sistema não for Windows nem Unix/Linux, apenas imprima uma linha em branco
        print('\n' * 100)

    agora = datetime.datetime.now()
    formato_personalizado = agora.strftime("%Y-%m-%d %H:%M:%S")
    print(f'\t ===> {formato_personalizado} <===\n')

def monitorar_usuarios_windows():
    global usuarios_atuais

    try:
        # Obtém a lista de usuários logados
        usuarios = psutil.users()

        # Filtra a lista para incluir apenas os usuários do Windows
        novos_usuarios = {usuario.name for usuario in usuarios if platform.system() == 'Windows'}

        # Determina quais usuários são novos e quais foram desconectados
        usuarios_conectados = novos_usuarios - usuarios_atuais
        usuarios_desconectados = usuarios_atuais - novos_usuarios

        agora = datetime.datetime.now()
        dataHora = agora.strftime("%d-%m-%Y %H:%M:%S")
        nomeTXT = agora.strftime("LogUsuarios_%d-%m-%Y")
        diretorioLog = f'C:\\script\\logs\\AcessosServidores\\TXTs\\{nomeTXT}.txt'

        # Registra os usuários conectados
        for usuario in usuarios_conectados:
            saidaFormatada = f'{dataHora} => Usuario: {usuario} => Conectado!\n'

            print(saidaFormatada)
            with open(diretorioLog, 'a') as log_file:
                log_file.write(saidaFormatada)

        # Registra os usuários desconectados
        for usuario in usuarios_desconectados:
            saidaFormatada = f'{dataHora} => Usuario: {usuario} => Desconectado!\n'
            print(saidaFormatada)

            with open(diretorioLog, 'a') as log_file:
                log_file.write(saidaFormatada)

        # Atualiza o conjunto de usuários atuais
        usuarios_atuais = novos_usuarios

    except Exception as e:
        print(f"Ocorreu um erro: {e}")

verificar_e_criar_diretorio_pai()
manter_ultimos_arquivos()

while True:
    limpar_tela()
    monitorar_usuarios_windows()
    time.sleep(5)
