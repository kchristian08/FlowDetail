# 10 — Fluxo de Trabalho com Git e GitHub

| Campo | Informação |
|---|---|
| Projeto | FlowDetail |
| Identificador | DOC-DF-10 |
| Versão | 1.2 |
| Data de atualização | 15/12/2026 |
| Instituição | IFRN — Campus Caicó |
| Curso | Técnico em Informática para Internet |
| Disciplina relacionada | Tópicos Específicos I |
| Estratégia de versionamento | GitHub Flow |
| Status | Em utilização |

## 1. Identificação do projeto

O FlowDetail é um projeto de sistema web voltado à gestão de serviços de estética automotiva.

Sua proposta consiste em auxiliar o proprietário do estabelecimento no gerenciamento de clientes, veículos, serviços, agendamentos, orçamentos e movimentações financeiras.

O projeto é desenvolvido individualmente e possui um protótipo funcional denominado Beta 1.0, com o módulo de gerenciamento de serviços implementado e validado por testes automatizados.

O Git e o GitHub são utilizados para controlar as alterações, preservar o histórico de desenvolvimento, organizar atividades e integrar modificações ao repositório de maneira rastreável.

## 2. Objetivo do documento

Este documento apresenta a estratégia de gerenciamento de versões adotada no desenvolvimento do FlowDetail.

Seus objetivos são:

- Apresentar o fluxo de trabalho selecionado.
- Justificar a escolha da estratégia.
- Estabelecer convenções para branches e commits.
- Definir procedimentos de revisão e integração.
- Documentar as adaptações realizadas para o desenvolvimento individual.
- Demonstrar a aplicação prática do fluxo no repositório.
- Orientar as próximas etapas de desenvolvimento.

O documento também serve como evidência da utilização prática do Git e GitHub no contexto da disciplina de Tópicos Específicos I.

## 3. Estratégia adotada

O FlowDetail utiliza o **GitHub Flow** como estratégia de gerenciamento de versões.

O GitHub Flow é um fluxo de trabalho baseado na utilização de uma branch principal e de branches específicas para o desenvolvimento de alterações.

As modificações são realizadas separadamente, registradas por meio de commits, publicadas no GitHub e submetidas à revisão mediante Pull Requests.

Após a revisão, as alterações podem ser integradas à branch principal.

### 3.1. Justificativa da escolha

A escolha do GitHub Flow considera as seguintes características do projeto:

- Desenvolvimento individual.
- Projeto em fase inicial.
- Desenvolvimento incremental.
- Necessidade de manter um histórico organizado.
- Ausência de múltiplas versões simultaneamente em produção.
- Necessidade de revisar alterações antes da integração.
- Utilização do GitHub como plataforma de hospedagem do repositório.

O fluxo permite organizar atividades independentes sem estabelecer uma estrutura excessivamente complexa de branches permanentes.

Além disso, sua utilização facilita a documentação das decisões e a identificação das alterações realizadas em cada etapa.

### 3.2. Comparação com outras estratégias

| Estratégia | Características gerais | Adequação ao contexto atual |
|---|---|---|
| GitHub Flow | Branch principal, branches de trabalho e Pull Requests. | Adequado ao desenvolvimento individual e incremental do FlowDetail. |
| Git Flow | Estrutura com branches principais, desenvolvimento, funcionalidades, releases e correções emergenciais. | Apresenta uma estrutura mais complexa do que a necessária no estágio atual. |
| Trunk-Based Development | Integrações frequentes em uma linha principal de desenvolvimento, com alterações pequenas e branches de curta duração, quando utilizadas. | Pode ser considerado futuramente, especialmente com maior maturidade dos testes automatizados. |

A escolha do GitHub Flow não significa que as demais estratégias sejam inadequadas de maneira geral.

A decisão considera especificamente as necessidades, a dimensão e o estágio atual do FlowDetail.

## 4. Organização das branches

### 4.1. Branch principal

A branch `main` representa a linha principal de desenvolvimento do repositório.

Ela reúne as alterações que foram revisadas e integradas por meio de Pull Requests.

As novas modificações deverão ser desenvolvidas em branches específicas, evitando alterações realizadas diretamente na `main`.

Durante a etapa atual de documentação, a branch principal representa a versão consolidada dos documentos.

Nas próximas etapas, também deverá reunir as versões integradas do código-fonte.

### 4.2. Branches de trabalho

Cada atividade deverá ser desenvolvida em uma branch criada a partir da versão atualizada da `main`.

A branch deverá possuir um nome relacionado ao objetivo da alteração.

### 4.3. Convenções de nomenclatura

| Prefixo | Finalidade | Exemplo |
|---|---|---|
| docs/ | Criação ou atualização da documentação. | docs/revisao-requisitos-regras |
| feat/ | Implementação de funcionalidades. | feat/cadastro-servicos |
| fix/ | Correção de problemas. | fix/validacao-preco |
| refactor/ | Reorganização do código sem alteração intencional de comportamento. | refactor/estrutura-aplicacao |
| test/ | Inclusão ou manutenção de testes. | test/cadastro-servicos |
| chore/ | Atividades auxiliares de manutenção e configuração. | chore/configuracao-ambiente |

Até a data de referência deste documento, as branches de trabalho utilizadas pertencem ao grupo `docs/`.

Os demais prefixos constituem convenções previstas para as próximas etapas.

## 5. Padrão de commits

Os commits deverão representar alterações reais, relacionadas e identificáveis.

As mensagens deverão utilizar o seguinte formato:

`tipo: descrição da alteração`

### 5.1. Tipos de commits

| Tipo | Finalidade |
|---|---|
| docs | Alterações na documentação. |
| feat | Implementação de funcionalidades. |
| fix | Correção de problemas. |
| refactor | Reorganização do código. |
| test | Inclusão ou manutenção de testes. |
| chore | Configurações e atividades auxiliares. |

### 5.2. Exemplos de commits realizados

- `docs: padroniza nome e diretório da documentação`
- `docs: adiciona visão geral e escopo do FlowDetail`
- `docs: complementa documentação do GitHub Flow`
- `docs: atualiza documentação base do FlowDetail`
- `docs: consolida requisitos e regras de negócio do FlowDetail`

### 5.3. Boas práticas

Os commits deverão:

- Possuir mensagens claras e objetivas.
- Representar alterações relacionadas entre si.
- Evitar a inclusão de arquivos desnecessários.
- Ser realizados após a conferência das modificações.
- Preservar a rastreabilidade do desenvolvimento.

Não deverão ser criados commits artificiais apenas para aumentar a quantidade de registros no histórico.

## 6. Fluxo de trabalho adotado

O desenvolvimento deverá seguir as etapas descritas nesta seção.

### 6.1. Atualização da branch principal

Antes de iniciar uma atividade, o desenvolvedor deverá atualizar a branch principal.

```bash
git switch main
git pull origin main
git status
```

O estado do repositório deverá ser verificado antes da criação de uma nova branch.

### 6.2. Criação da branch de trabalho

```bash
git switch -c docs/nome-da-alteracao
```

A nomenclatura deverá corresponder ao tipo e à finalidade da atividade.

### 6.3. Desenvolvimento da alteração

As modificações deverão ser realizadas exclusivamente nos arquivos relacionados à atividade.

Durante esta etapa, poderão ser utilizadas ferramentas de edição, desenvolvimento e apoio técnico.

A responsabilidade pela conferência e integração das alterações permanece com o desenvolvedor do projeto.

### 6.4. Verificação das alterações

Antes do staging, deverão ser utilizados comandos de inspeção, conforme necessário:

```bash
git status
git diff
git diff --check
git diff --stat
```

Esses comandos permitem verificar os arquivos modificados, analisar o conteúdo das alterações e identificar determinados problemas de formatação.

A ausência de erros no comando `git diff --check` não substitui a revisão do conteúdo ou a execução de testes.

### 6.5. Preparação dos arquivos

Os arquivos relacionados à atividade deverão ser adicionados à área de staging.

Exemplo:

```bash
git add Docs/10-fluxo-git.md Docs/11-evidencias-git.md
```

Após o staging, deverão ser verificadas as alterações preparadas:

```bash
git status
git diff --cached --check
git diff --cached --stat
```

Sempre que possível, os arquivos deverão ser selecionados explicitamente, evitando a inclusão acidental de alterações não relacionadas.

### 6.6. Criação do commit

```bash
git commit -m "docs: descreve a alteração realizada"
```

O histórico poderá ser consultado mediante os seguintes comandos:

```bash
git log --oneline -5
git show --stat HEAD
```

### 6.7. Publicação da branch

```bash
git push -u origin nome-da-branch
```

O parâmetro `-u` estabelece a relação de rastreamento entre a branch local e a branch remota.

### 6.8. Criação do Pull Request

Após a publicação da branch, deverá ser aberto um Pull Request no GitHub.

O Pull Request deverá utilizar:

- Branch de destino: `main`.
- Branch de origem: branch correspondente à atividade.

O Pull Request deverá apresentar um título objetivo e uma descrição suficiente para compreender as alterações.

### 6.9. Revisão do Pull Request

Antes da integração, deverão ser verificados:

- Objetivo da alteração.
- Branch de origem e destino.
- Commits incluídos.
- Arquivos modificados.
- Coerência das alterações.
- Possíveis conflitos.
- Resultados das verificações e testes aplicáveis.

Durante o desenvolvimento individual, essa conferência é realizada pelo próprio responsável pelo projeto.

A autorrevisão não equivale à revisão independente realizada por outro desenvolvedor.

### 6.10. Integração à branch principal

Após a revisão, as alterações poderão ser integradas à `main`.

Até a data de referência, o projeto utiliza merge commits para registrar a integração dos Pull Requests.

Essa escolha permite preservar os commits das branches de trabalho e identificar os eventos de integração no histórico.

### 6.11. Sincronização do ambiente local

Após o merge, a branch principal local deverá ser atualizada:

```bash
git switch main
git pull origin main
git status
git log --oneline -5
```

A branch de trabalho poderá ser mantida ou excluída após a confirmação da integração, conforme a necessidade.

## 7. Representação do fluxo

```mermaid
flowchart TD
    A[Atualizar a main] --> B[Criar branch de trabalho]
    B --> C[Desenvolver alteração]
    C --> D[Verificar arquivos modificados]
    D --> E{Alteração adequada?}
    E -- Não --> C
    E -- Sim --> F[Realizar staging]
    F --> G[Criar commit]
    G --> H[Publicar branch]
    H --> I[Abrir Pull Request]
    I --> J[Revisar alterações]
    J --> K{Revisão satisfatória?}
    K -- Não --> C
    K -- Sim --> L[Realizar merge]
    L --> M[Sincronizar main local]
    M --> A
```

O fluxo representa o procedimento adotado para organizar as alterações do projeto de maneira incremental.

## 8. Estrutura dos Pull Requests

Os Pull Requests deverão apresentar, preferencialmente, a seguinte organização:

### Objetivo

Descrição da finalidade da alteração.

### Alterações realizadas

Identificação dos arquivos, funcionalidades ou documentos modificados.

### Justificativa

Explicação da necessidade da alteração e de sua contribuição para o projeto.

### Verificações

Registro das conferências realizadas e dos testes aplicáveis.

### Observações

Informações complementares, limitações, dependências e decisões pendentes.

As verificações deverão ser registradas de acordo com o trabalho efetivamente realizado.

## 9. Adaptações do GitHub Flow

### 9.1. Desenvolvimento individual

O FlowDetail é desenvolvido individualmente.

Por esse motivo, não existe uma equipe permanente responsável pela revisão dos Pull Requests.

O próprio desenvolvedor realiza a conferência das alterações antes da integração.

Essa adaptação mantém a etapa de revisão do fluxo, considerando as limitações de um projeto individual.

### 9.2. Convenções de nomenclatura

A utilização de prefixos nas branches e nos commits permite identificar a natureza das alterações.

Essas convenções complementam o GitHub Flow sem modificar sua estrutura principal.

### 9.3. Desenvolvimento incremental

O desenvolvimento é organizado em atividades específicas.

Até a data de referência, foram realizadas atividades relacionadas à documentação, à padronização do projeto e à consolidação dos requisitos.

A implementação do protótipo deverá utilizar a mesma estratégia de versionamento.

### 9.4. Preservação do histórico

A integração por merge commits permite identificar os Pull Requests e os commits de trabalho no histórico da branch principal.

O projeto deverá preservar esse histórico, evitando reescritas desnecessárias de commits já publicados.

## 10. Aplicação prática no repositório

A tabela apresenta os Pull Requests integrados à branch `main` até a data de referência desta versão.

| PR | Branch | Alteração realizada |
|---|---|---|
| [#1](https://github.com/kchristian08/FlowDetail/pull/1) | docs/github-flow | Documentação da estratégia GitHub Flow. |
| [#2](https://github.com/kchristian08/FlowDetail/pull/2) | docs/padronizacao-flowdetail | Padronização do nome do projeto e do diretório de documentação. |
| [#3](https://github.com/kchristian08/FlowDetail/pull/3) | docs/visao-geral-escopo | Inclusão dos documentos de visão geral e escopo. |
| [#4](https://github.com/kchristian08/FlowDetail/pull/4) | docs/evidencias-git | Inclusão das evidências de utilização do Git e GitHub. |
| [#5](https://github.com/kchristian08/FlowDetail/pull/5) | docs/complementa-fluxo-git | Complementação da documentação do GitHub Flow. |
| [#6](https://github.com/kchristian08/FlowDetail/pull/6) | docs/atualizacao-documentacao-base | Atualização do README, da visão geral e do escopo. |
| [#7](https://github.com/kchristian08/FlowDetail/pull/7) | docs/revisao-requisitos-regras | Consolidação da especificação de requisitos e das regras de negócio. |

Esses registros demonstram a aplicação prática do fluxo escolhido durante a etapa de organização documental.

Os identificadores dos commits, os merges e as demais evidências encontram-se consolidados no documento `Docs/11-evidencias-git.md`.

## 11. Aplicação nas próximas etapas

A estratégia GitHub Flow continuará sendo utilizada durante o desenvolvimento do protótipo Beta 1.0.

Estão previstas atividades relacionadas a:

- Configuração do ambiente de desenvolvimento.
- Estruturação da aplicação Flask.
- Configuração do banco de dados SQLite.
- Implementação do gerenciamento de serviços.
- Desenvolvimento das interfaces.
- Validação dos dados.
- Realização de testes.
- Documentação da instalação e execução.

Essas atividades representam planejamento futuro, não funcionalidades já implementadas.

Os nomes das branches e a divisão dos commits deverão corresponder ao trabalho efetivamente realizado.

## 12. Relação com a avaliação acadêmica

A documentação do fluxo permite apresentar evidências relacionadas aos seguintes aspectos:

| Aspecto | Evidência prevista |
|---|---|
| Aplicação do fluxo | Branches, commits, Pull Requests e merges registrados. |
| Justificativa da escolha | Análise da adequação do GitHub Flow ao projeto individual. |
| Documentação | Procedimentos, convenções e registros documentais. |
| Histórico de desenvolvimento | Histórico de commits e integrações. |
| Evidências e apresentação | Links do repositório, Pull Requests e registros do terminal. |

A relação apresentada não constitui atribuição de nota ou confirmação de aprovação na disciplina.

A avaliação permanece sob responsabilidade do professor.

## 13. Manutenção do documento

Este documento deverá ser atualizado quando houver:

- Alteração da estratégia de versionamento.
- Inclusão ou revisão de convenções.
- Modificação dos procedimentos de integração.
- Mudança na organização do desenvolvimento.
- Necessidade de registrar novas adaptações do fluxo.

As evidências históricas detalhadas deverão ser mantidas no documento DOC-DF-11, evitando duplicação desnecessária de informações.

## 14. Repositório e documentos relacionados

Repositório oficial:

https://github.com/kchristian08/FlowDetail

Documentos relacionados:

- `README.md`
- `Docs/01-visao-geral.md`
- `Docs/02-escopo.md`
- `Docs/03-especificacao-requisitos.md`
- `Docs/04-regras-negocio.md`
- `Docs/11-evidencias-git.md`

## 15. Referências

GIT. **Git Documentation**. Disponível em: https://git-scm.com/. Acesso registrado na versão anterior: 19 out. 2026.

CHACON, Scott; STRAUB, Ben. **Pro Git**. 2. ed. Apress, 2014. Disponível em: https://git-scm.com/book/en/v2. Acesso registrado na versão anterior: 19 out. 2026.

**Gerenciando Branches com Git-flow, GitHub Flow e TBD**. Engenharia de Software Moderna. Disponível em: https://engsoftmoderna.info/artigos/gitflow.html. Acesso registrado na versão anterior: 19 out. 2026.


## 15.1. Consolidação do fluxo durante a implementação da Beta 1.0

Durante a implementação da Beta 1.0, a estratégia GitHub Flow foi aplicada ao desenvolvimento do código-fonte, à correção de problemas e à validação automatizada do sistema.

### Pull Requests complementares

| PR | Branch | Finalidade |
|---|---|---|
| [#8](https://github.com/kchristian08/FlowDetail/pull/8) | docs/atualizacao-evidencias-git | Atualização das evidências de versionamento. |
| [#9](https://github.com/kchristian08/FlowDetail/pull/9) | feat/estrutura-inicial | Configuração do ambiente e inicialização do Flask. |
| [#10](https://github.com/kchristian08/FlowDetail/pull/10) | feat/interface-inicial | Implementação da interface HTML e CSS. |
| [#11](https://github.com/kchristian08/FlowDetail/pull/11) | feat/banco-de-dados | Configuração do SQLite e criação da tabela de serviços. |
| [#12](https://github.com/kchristian08/FlowDetail/pull/12) | feat/cadastro-servicos | Cadastro e listagem de serviços. |
| [#13](https://github.com/kchristian08/FlowDetail/pull/13) | feat/gerenciamento-servicos | Edição, exclusão e confirmação com JavaScript. |
| [#14](https://github.com/kchristian08/FlowDetail/pull/14) | fix/mensagem-exclusao | Correção da mensagem de exclusão. |
| [#15](https://github.com/kchristian08/FlowDetail/pull/15) | test/validacao-prototipo | Implementação dos testes automatizados. |

### Ampliação das convenções

Além das convenções inicialmente estabelecidas, foram utilizados os seguintes tipos de commit e prefixos de branch:

| Convenção | Finalidade |
|---|---|
| test/ | Branch destinada à implementação de testes. |
| test: | Criação ou atualização de testes. |
| style: | Alterações na apresentação visual da interface. |
| chore: | Configurações e atividades de manutenção do projeto. |

### Verificações durante o desenvolvimento

A verificação das alterações passou a incluir:

- Conferência da branch atual.
- Compilação dos arquivos Python.
- Testes HTTP utilizando o cliente de testes do Flask.
- Verificação da persistência dos dados no SQLite.
- Verificação dos arquivos ignorados pelo Git.
- Execução de testes automatizados.
- Conferência das alterações preparadas antes dos commits.

### Resolução de problemas

Durante a implementação da edição de serviços, um commit foi registrado incorretamente na branch main local.

O problema foi identificado por meio dos comandos git status, git branch e git log.

A correção consistiu no reposicionamento das referências locais, preservando o commit original e as alterações pendentes.

Nenhum histórico remoto precisou ser sobrescrito.

### Resultado da aplicação do fluxo

A estratégia adotada permitiu organizar separadamente a documentação, a estrutura inicial, as interfaces, a persistência de dados, as funcionalidades, as correções e os testes.

Até a integração do Pull Request #15, foram registradas 15 integrações por Pull Requests, mantendo o desenvolvimento incremental e a rastreabilidade das alterações.

A estratégia GitHub Flow continuará sendo utilizada durante a evolução do FlowDetail.

## 16. Histórico de versões

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | — | Documentação inicial e complementações da estratégia GitHub Flow. |
| 1.1 | 12/12/2026 | Consolidação dos procedimentos, justificativa da estratégia, convenções, representação do fluxo e atualização dos registros até o Pull Request #7. |
| 1.2 | 15/12/2026 | Consolidação do fluxo utilizado na implementação da Beta 1.0, atualização dos Pull Requests até o PR #15 e registro das práticas de validação e resolução de problemas. |

---

**Status:** estratégia de versionamento em utilização no projeto FlowDetail.

