# 📋 Registra Log de Usuários (Windows)

Script em **Python** que monitora, em tempo real, os usuários conectados e desconectados de uma máquina **Windows** (especialmente útil em **servidores** com acessos via RDP / Área de Trabalho Remota) e registra cada evento em arquivos de log diários no formato `.txt`.

> 🟢 **Código aberto** — sinta-se à vontade para baixar, testar, modificar e usar como quiser.

---

## ✨ O que ele faz

- 🔎 Verifica a cada **5 segundos** quais usuários estão logados na máquina.
- 🟢 Detecta **novas conexões** e ❌ **desconexões** comparando com o estado anterior.
- 📝 Registra cada evento (data, hora, usuário e status) em um arquivo `.txt`.
- 📅 Cria **um arquivo de log por dia** (ex.: `LogUsuarios_17-06-2026.txt`).
- 🧹 Faz a **limpeza automática**, mantendo apenas os últimos **120 arquivos** de log.
- 📂 Cria automaticamente a pasta de destino caso ela ainda não exista.
- 🖥️ Limpa a tela do console a cada ciclo e exibe a data/hora atual da verificação.

---

## ⚙️ Como funciona (passo a passo)

1. Ao iniciar, o script garante que o diretório de logs exista
   (`C:\script\logs\AcessosServidores\TXTs\`) — criando-o se necessário.
2. Faz a limpeza dos logs antigos, mantendo os últimos 120 arquivos.
3. Entra em um **loop infinito** que, a cada 5 segundos:
   - Limpa a tela e mostra a data/hora atual;
   - Obtém a lista de usuários logados (via [`psutil`](https://pypi.org/project/psutil/));
   - Compara com a lista anterior para descobrir quem **conectou** e quem **desconectou**;
   - Escreve cada evento no arquivo de log do dia e também no console.

### Formato de cada linha do log

```
17-06-2026 09:47:13 => Usuario: fulano => Conectado!
17-06-2026 10:03:40 => Usuario: ciclano => Desconectado!
```

| Campo        | Descrição                                  |
|--------------|--------------------------------------------|
| `17-06-2026` | Data do evento (dd-mm-aaaa)                |
| `09:47:13`   | Hora do evento (HH:MM:SS)                  |
| `Usuario`    | Nome do usuário                            |
| `Conectado!` / `Desconectado!` | Status do evento         |

---

## 🖼️ Exemplos de funcionamento

Os arquivos de log gerados, organizados por dia, dentro da pasta de destino:

![Pasta de logs gerada](image_exemplo/logs_pasta.png)

Conteúdo de um arquivo `.txt` de log (nomes de usuário borrados por privacidade):

![Exemplo de arquivo TXT](image_exemplo/logs_txt_exemplo.png)

---

## 🚀 Como usar

### Pré-requisitos

- **Windows**
- **Python 3** instalado ([python.org](https://www.python.org/downloads/))
- Biblioteca **psutil**

### Instalação

```bash
pip install psutil
```

### Executando

```bash
python teste101-1_registraLogUsuarios.py
```

O script ficará rodando continuamente. Para encerrar, pressione **`Ctrl + C`** no console.

> 💡 **Dica:** em servidores, você pode configurar o script para iniciar junto com o Windows
> (via *Agendador de Tarefas* / *Task Scheduler*) para manter o monitoramento sempre ativo.

---

## 🛠️ Configurações personalizáveis

Você pode ajustar diretamente no código:

| O que                      | Onde                                                                 |
|----------------------------|----------------------------------------------------------------------|
| 📁 Pasta dos logs          | Variável de caminho `C:\script\logs\AcessosServidores\TXTs\`        |
| 🔢 Quantidade de arquivos a manter | Parâmetro `manter_ultimos_n=120` na função `manter_ultimos_arquivos` |
| ⏱️ Intervalo de verificação | `time.sleep(5)` no final do script (em segundos)                    |

---

## 📦 Estrutura do projeto

```
ScriptLogsUsuarios/
├── teste101-1_registraLogUsuarios.py   # Script principal
├── image_exemplo/                       # Imagens de exemplo
│   ├── logs_pasta.png
│   └── logs_txt_exemplo.png
└── README.md
```

---

## 📄 Licença

Projeto de **código aberto**. Use, estude, modifique e compartilhe livremente. 🎉
