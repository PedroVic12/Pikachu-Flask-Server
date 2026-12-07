# Pesquisador do Google

O script abre o Google Chrome, pesquisa o tema no Google por diferentes
perspectivas e reúne resultados, trechos das páginas e links de referência.
Ao final, salva `documento.md` e `relatorio_pesquisa.docx` nesta pasta.

## Requisitos

```bash
pip install playwright rich python-docx
playwright install chrome
```

Execute o script e informe o tema quando solicitado:

```bash
python script_web_buscador.py
```

O Chrome é aberto em modo visível. Se o Google solicitar consentimento ou
apresentar um bloqueio, resolva-o manualmente no navegador e tente novamente.
O relatório reúne as páginas que a busca encontrou; confira as referências
originais e não considere a pesquisa uma garantia de cobertura exaustiva.

### 4. Como transformar em ícone na Área de Trabalho (PyInstaller)

Para gerar o executável com console visível (para você digitar o assunto no **Rich** e acompanhar os logs em tempo real):

1. No terminal, dentro da pasta onde está o `agentes_copilot_rh.py`, rode:

```bash
pyinstaller --onefile --console --name "Pesquisa_Copilot_RH" agentes_copilot_rh.py


(Se tiver um arquivo .ico personalizado, basta adicionar --icon=seu_icone.ico no comando acima).
2. Vá até a pasta dist/ que foi criada, clique com o botão direito em Pesquisa_Copilot_RH.exe > Mostrar mais opções > Enviar para > Área de trabalho (criar atalho).
