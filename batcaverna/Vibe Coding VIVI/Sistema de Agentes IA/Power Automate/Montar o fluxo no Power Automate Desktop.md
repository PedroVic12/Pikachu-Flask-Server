# Montar o fluxo no Power Automate Desktop


1. Abra o Power Automate no menu Iniciar do Windows e clique em + Novo fluxo.
2. Deixe a janela do Copilot (ou do Microsoft Teams na aba do Copilot) aberta na tela.
3. No painel esquerdo do Power Automate, arraste as ações abaixo nesta ordem:

Ordem	Ação no Power Automate	Como configurar
1	Focar janela (UI Automation > Gerenciamento de janelas)	Selecione a janela aberta do Copilot ou Microsoft Teams.
2	Definir texto da área de transferência	Cole o prompt que você quer pesquisar (ex: "Pesquise na web as novidades...").
3	Clicar no elemento da interface do usuário na janela	Clique em Adicionar elemento da IU, aponte o mouse para a caixa de digitação do Copilot e segure Ctrl + Clique esquerdo para capturar.
4	Enviar teclas	Envie {Control}({V}) seguido de {Return} (isso cola o prompt e aperta Enter).
5	Aguardar (Fluxo)	Defina 25 segundos (tempo para o Copilot pesquisar na internet e terminar de escrever).
6	Clicar no elemento da interface do usuário na janela	Capture o botão Copiar (ícone de duas folhinhas) que fica logo abaixo da resposta do Copilot.
7	Executar script Python (ou Executar aplicativo)	Em Executar aplicativo, aponte para o python.exe e passe C:\Automacao\gerar_documento.py nos argumentos.


