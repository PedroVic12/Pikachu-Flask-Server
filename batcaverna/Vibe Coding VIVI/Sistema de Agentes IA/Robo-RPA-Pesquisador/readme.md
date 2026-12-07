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
