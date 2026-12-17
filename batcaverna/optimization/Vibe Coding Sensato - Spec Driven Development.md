# Criando um site estilo Kanban com Spec Driven Development usando Antigravity IA


## O que é o Urdume?

O **Urdume** é um *scaffold* (andaime) open source desenvolvido pelo *Curso em Vídeo* para auxiliar no desenvolvimento de software através de IA (02:22). Ele funciona como uma estrutura temporária que serve de base para a criação de projetos, facilitando o trabalho com agentes de IA antes da versão final ser colocada no ar (02:30-02:58).

Suas principais características incluem:

*   **Suporte a Multiagentes:** O scaffold permite trabalhar com múltiplos agentes de IA simultaneamente para a construção do software (03:03).
*   **Ferramentas Integradas:** Ele vem equipado com 25 *skills* próprias, além de incluir ferramentas específicas para o gerenciamento de projetos, como um **planejador de projetos** e um **painel Kanban** (08:43, 13:56).
*   **Compatibilidade:** O Urdume é compatível com os principais *harnesses* de desenvolvimento do mercado, como *Antigravity*, *Claude Code*, *Codex* e *Cursor* (09:02).
*   **Segurança:** O sistema conta com travas de segurança para evitar o vazamento de arquivos sensíveis, como o `.env`, e chaves de acesso (09:54, 10:16).
*   **Eficiência de Tokens:** Por ser baseado em *Spec-Driven Development* (SDD), o Urdume permite que o desenvolvedor especifique com clareza o que deve ser construído, o que possibilita o uso de modelos de IA mais leves e a economia significativa de *tokens* (15:21, 26:26).

## Como utilizar o Planejador de Projetos do Urdume

O planejador de projetos do *Urdume* funciona como uma ferramenta de auxílio para estruturar a especificação do seu software, permitindo que você guie a IA sem precisar escrever prompts complexos manualmente. Aqui está o passo a passo de como ele funciona:

*   **Abertura da ferramenta:** Após ativar o projeto no seu *harness* (como o *Antigravity*), abra a pasta do projeto no seu explorador de arquivos e localize a ferramenta chamada **planejamento** (13:56-14:10).
*   **Interação guiada:** O planejador apresenta uma sequência de perguntas estruturadas sobre o sistema (fases de planejamento). Você deve ler as perguntas e responder diretamente na ferramenta, definindo objetivos, problemas a serem resolvidos e prioridades (14:52, 15:21).
*   **Definição de prioridades:** Durante o preenchimento, você classifica os requisitos como prioridade alta, média ou baixa, o que ajuda o agente de IA a organizar a ordem de implementação (16:26-16:43).
*   **Geração de prompts:** Ao concluir as respostas da entrevista, o próprio planejador gera os prompts formatados corretamente. Você apenas copia esses prompts e os cola no chat do seu agente de IA (como o *Antigravity*) para executar cada fase do desenvolvimento (17:16-17:30).
*   **Painel Kanban:** Enquanto utiliza o planejador, você pode manter a ferramenta **painel** aberta simultaneamente. Ela exibe o status de desenvolvimento (o que está parado, em andamento ou concluído) conforme você avança nas tarefas especificadas (14:10, 14:25).


## Fases de Planejamento do Urdume

O método de planejamento no *Urdume* é estruturado como uma sequência de perguntas (ou entrevista) que o desenvolvedor deve responder no planejador de projetos. Essas fases garantem que a especificação seja clara, evitando que a IA precise tomar decisões por conta própria. As etapas principais incluem (15:07 - 17:10):

*   **Por que (Objetivo):** Definição do motivo da existência do projeto e qual problema ele resolve (15:09, 15:21).
*   **O que (Escopo e Requisitos):** Identificação dos objetivos, do que está dentro ou fora da solução e quais são as prioridades (alta, média e baixa) (15:09, 16:30).
*   **Quais são as regras:** Definição das diretrizes que o software deve seguir (15:10).
*   **Como (Implementação):** Descrição de como o sistema será construído e como as funcionalidades serão executadas (15:12).
*   **Que visual (Design):** Definição da personalidade do software, design das telas e criação da logo (15:14, 18:48).
*   **Suposições:** Levantamento de dependências e expectativas sobre o projeto (17:03).


## Como o Spec-Driven Development (SDD) economiza tokens?

Essa abordagem gera duas economias principais:

*   **Evita retrabalho:** Ao definir as regras e o escopo previamente, você reduz as chances de a IA criar algo que não era o esperado, evitando que você precise pedir correções repetidamente (15:55-16:02).
*   **Uso de modelos leves:** Como a especificação técnica é detalhada, não é necessário utilizar modelos de IA extremamente pesados e caros para "imaginar" o funcionamento do sistema; modelos mais simples e leves são suficientes para realizar a implementação (26:35-26:45).