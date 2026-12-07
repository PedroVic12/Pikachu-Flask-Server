# Pesquisador Web

Programa de terminal com Rich: informe um tema, execute cinco buscas
temáticas com DDGS, extraia o texto das páginas encontradas e salve relatórios
Markdown e Word. Não abre navegador e não precisa de FastAPI, LLM ou chave de
API.

## Instalação

Requer Python 3.10 ou superior e acesso à internet. Use um ambiente virtual
para não instalar pacotes no Python do sistema.

### Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe script_web_buscador.py
```

### Linux (incluindo Garuda)

```bash
python -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python script_web_buscador.py
```

## Executar

Digite o tema no terminal. O programa faz cinco buscas diferentes, com até
cinco resultados por busca, reúne links e trechos e tenta extrair o texto de
cada página. Os arquivos são gravados em `relatorios/` com nomes exclusivos
para não sobrescrever pesquisas anteriores.

O texto extraído é limitado a 50.000 caracteres por página. Páginas
indisponíveis, paywalls e limites temporários dos buscadores podem impedir a
extração integral. DDGS não exige uma chave, mas precisa de internet e pode
ser limitado pelos buscadores.

Opcionalmente, gere um executável:

```bash
python -m pip install pyinstaller
pyinstaller --onefile --console --name "Pesquisador_Web" script_web_buscador.py
```

## Gerar relatório RAG a partir de um DOCX

O script `rag_pesquisa_automatica_local.py` lê um arquivo Word (`.docx`),
divide o conteúdo em trechos com sobreposição e usa BM25 para recuperar os
trechos mais relacionados ao tema. Assim, o documento inteiro não é enviado
ao modelo de uma só vez. A recuperação é lexical, não usa embeddings; aumente
o número de trechos na execução (até 16) quando precisar de mais contexto.

Esse fluxo usa o modelo local `qwen2.5:7b` pelo Ollama. Instale e inicie o
Ollama e baixe o modelo uma vez:

```bash
ollama pull qwen2.5:7b
```

Com as dependências do `requirements.txt` instaladas, execute:

```bash
python rag_pesquisa_automatica_local.py
```

Informe o caminho do DOCX, o tema e quantos trechos devem ser enviados ao
modelo (12 por padrão). Se houver um DOCX em `relatorios/`, ele será sugerido
como caminho padrão. O relatório Markdown é salvo ao lado do documento de
entrada com um nome exclusivo. O Ollama usa uma janela de contexto de 16.384
tokens; o uso de memória e o tempo de geração dependem do computador.
