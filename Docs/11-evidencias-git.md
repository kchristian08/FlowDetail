# 11 — Evidências da Utilização do Git e GitHub

| Campo | Informação |
|---|---|
| Projeto | FlowDetail |
| Identificador | DOC-DF-11 |
| Versão | 1.2 |
| Data de atualização | 15/12/2026 |
| Instituição | IFRN — Campus Caicó |
| Curso | Técnico em Informática para Internet |
| Disciplina relacionada | Tópicos Específicos I |
| Estratégia adotada | GitHub Flow |
| Status | Em atualização contínua |

## 1. Objetivo

Este documento reúne as evidências da utilização prática do Git e GitHub durante o desenvolvimento do projeto FlowDetail.

Seu objetivo consiste em demonstrar a aplicação do controle de versões, da organização de branches, da criação de commits, da revisão de alterações e da integração por meio de Pull Requests.

Os registros apresentados complementam o documento DOC-DF-10, responsável pela definição e justificativa da estratégia de versionamento adotada.

Este documento também serve como evidência das atividades desenvolvidas no contexto da disciplina de Tópicos Específicos I.

## 2. Identificação do repositório

| Informação | Valor |
|---|---|
| Nome do repositório | FlowDetail |
| Plataforma | GitHub |
| Proprietário | kchristian08 |
| Branch principal | main |
| Modalidade de desenvolvimento | Individual |
| Estratégia de versionamento | GitHub Flow |

Repositório oficial:

https://github.com/kchristian08/FlowDetail

## 3. Estratégia aplicada

O desenvolvimento do FlowDetail utiliza o GitHub Flow.

As atividades são realizadas em branches específicas, criadas a partir da versão atualizada da branch principal.

As alterações são verificadas, registradas em commits, publicadas no GitHub e submetidas à integração mediante Pull Requests.

Por se tratar de um projeto individual, a revisão das alterações é realizada pelo próprio desenvolvedor, podendo contar com ferramentas de apoio técnico.

A responsabilidade pela verificação e integração permanece com o responsável pelo projeto.

A descrição completa da estratégia e sua justificativa estão disponíveis em `Docs/10-fluxo-git.md`.

## 4. Branches utilizadas

A tabela apresenta as branches de trabalho utilizadas nos Pull Requests integrados até o encerramento do PR #7.

| Branch | Finalidade | PR |
|---|---|---|
| main | Linha principal do desenvolvimento. | — |
| docs/github-flow | Documentação inicial do GitHub Flow. | #1 |
| docs/padronizacao-flowdetail | Padronização do nome do projeto e dos caminhos da documentação. | #2 |
| docs/visao-geral-escopo | Criação dos documentos de visão geral e escopo. | #3 |
| docs/evidencias-git | Criação do documento de evidências. | #4 |
| docs/complementa-fluxo-git | Complementação da documentação do fluxo de trabalho. | #5 |
| docs/atualizacao-documentacao-base | Atualização do README, da visão geral e do escopo. | #6 |
| docs/revisao-requisitos-regras | Consolidação da especificação de requisitos e das regras de negócio. | #7 |

A tabela representa o histórico de utilização das branches, independentemente de sua permanência no repositório local ou remoto.

As branches poderão ser consultadas em:

https://github.com/kchristian08/FlowDetail/branches

## 5. Histórico de commits

Os commits apresentados nesta seção correspondem aos principais registros de trabalho associados aos sete Pull Requests integrados.

| Hash | Mensagem | PR |
|---|---|---|
| `5a9f8d1` | docs: documenta fluxo de trabalho GitHub Flow | #1 |
| `d91131d` | docs: padroniza nome e diretório da documentação | #2 |
| `6ce5ba7` | docs: adiciona visão geral e escopo do FlowDetail | #3 |
| `1d6f784` | docs: adiciona evidências de utilização do Git e GitHub | #4 |
| `75891f4` | docs: complementa documentação do GitHub Flow | #5 |
| `d225f7d` | docs: atualiza documentação base do FlowDetail | #6 |
| `9f02154` | docs: consolida requisitos e regras de negócio do FlowDetail | #7 |

As mensagens demonstram a utilização da convenção:

`tipo: descrição da alteração`

Os registros representam alterações documentais efetivamente realizadas.

Esta tabela não constitui uma listagem exaustiva de todos os commits existentes no repositório.

O histórico completo poderá ser consultado em:

https://github.com/kchristian08/FlowDetail/commits/main/

## 6. Pull Requests integrados

### 6.1. PR #1 — Documentação do GitHub Flow

| Informação | Registro |
|---|---|
| Branch | docs/github-flow |
| Commit principal | `5a9f8d1` |
| Merge commit | `7a31391` |
| Destino | main |
| Situação | Integrado |

Objetivo: documentar a estratégia de gerenciamento de versões adotada pelo projeto.

Resultado: integração do documento `Docs/10-fluxo-git.md`.

Evidência:

https://github.com/kchristian08/FlowDetail/pull/1

### 6.2. PR #2 — Padronização do projeto

| Informação | Registro |
|---|---|
| Branch | docs/padronizacao-flowdetail |
| Commit principal | `d91131d` |
| Merge commit | `3a3ad55` |
| Destino | main |
| Situação | Integrado |

Objetivo: eliminar inconsistências relacionadas à nomenclatura do projeto e à organização dos documentos.

Resultado: padronização do nome FlowDetail e do diretório `Docs/`.

Evidência:

https://github.com/kchristian08/FlowDetail/pull/2

### 6.3. PR #3 — Visão geral e escopo

| Informação | Registro |
|---|---|
| Branch | docs/visao-geral-escopo |
| Commit principal | `6ce5ba7` |
| Merge commit | `60e1559` |
| Destino | main |
| Situação | Integrado |

Objetivo: estabelecer a visão geral e os limites iniciais do sistema.

Resultado: inclusão dos documentos:

- `Docs/01-visao-geral.md`
- `Docs/02-escopo.md`

Evidência:

https://github.com/kchristian08/FlowDetail/pull/3

### 6.4. PR #4 — Evidências de Git e GitHub

| Informação | Registro |
|---|---|
| Branch | docs/evidencias-git |
| Commit principal | `1d6f784` |
| Merge commit | `217ccca` |
| Destino | main |
| Situação | Integrado |

Objetivo: reunir evidências da aplicação prática do controle de versões.

Resultado: inclusão do documento `Docs/11-evidencias-git.md`.

Evidência:

https://github.com/kchristian08/FlowDetail/pull/4

### 6.5. PR #5 — Complementação do GitHub Flow

| Informação | Registro |
|---|---|
| Branch | docs/complementa-fluxo-git |
| Commit principal | `75891f4` |
| Merge commit | `a8253dc` |
| Destino | main |
| Situação | Integrado |

Objetivo: complementar a descrição da estratégia de versionamento adotada.

Resultado: ampliação da documentação dos procedimentos de utilização de branches, commits, revisão e integração.

Evidência:

https://github.com/kchristian08/FlowDetail/pull/5

### 6.6. PR #6 — Atualização da documentação base

| Informação | Registro |
|---|---|
| Branch | docs/atualizacao-documentacao-base |
| Commit principal | `d225f7d` |
| Merge commit | `6cf8694` |
| Destino | main |
| Arquivos modificados | 3 |
| Linhas adicionadas | 409 |
| Linhas removidas | 52 |
| Situação | Integrado |

Objetivo: consolidar os documentos responsáveis pela apresentação e delimitação do projeto.

Arquivos modificados:

- `README.md`
- `Docs/01-visao-geral.md`
- `Docs/02-escopo.md`

Resultados:

- Atualização da apresentação do FlowDetail.
- Consolidação dos objetivos e do escopo.
- Registro das tecnologias selecionadas para o protótipo.
- Distinção entre protótipo inicial e versão funcional completa.
- Atualização do contexto acadêmico.

Evidência:

https://github.com/kchristian08/FlowDetail/pull/6

### 6.7. PR #7 — Requisitos e regras de negócio

| Informação | Registro |
|---|---|
| Branch | docs/revisao-requisitos-regras |
| Commit principal | `9f02154` |
| Merge commit | `dfb62b3` |
| Destino | main |
| Arquivos modificados | 2 |
| Linhas adicionadas | 902 |
| Linhas removidas | 300 |
| Data de integração | 12/12/2026 |
| Situação | Integrado |

Objetivo: consolidar a documentação técnica do sistema, eliminando inconsistências entre a especificação de requisitos e as regras de negócio.

Arquivos modificados:

- `Docs/03-especificacao-requisitos.md`
- `Docs/04-regras-negocio.md`

Resultados:

- Atualização da especificação de requisitos para a versão 0.4.
- Atualização das regras de negócio para a versão 0.2.
- Preservação de 44 requisitos funcionais.
- Preservação de 10 requisitos não funcionais.
- Consolidação de 42 regras de negócio.
- Inclusão de 35 critérios de aceitação.
- Estabelecimento de referências entre requisitos e regras.
- Delimitação dos requisitos aplicáveis ao protótipo inicial.
- Reorganização das pendências de validação.

Os documentos permanecem como minutas para validação.

Nenhuma funcionalidade do sistema foi implementada neste Pull Request.

Evidência:

https://github.com/kchristian08/FlowDetail/pull/7

## 7. Histórico de integrações

| Pull Request | Commit de trabalho | Merge commit |
|---|---|---|
| #1 | `5a9f8d1` | `7a31391` |
| #2 | `d91131d` | `3a3ad55` |
| #3 | `6ce5ba7` | `60e1559` |
| #4 | `1d6f784` | `217ccca` |
| #5 | `75891f4` | `a8253dc` |
| #6 | `d225f7d` | `6cf8694` |
| #7 | `9f02154` | `dfb62b3` |

A utilização de merge commits permite distinguir os registros de desenvolvimento dos eventos de integração à branch principal.

## 8. Representação do histórico

O diagrama apresenta uma representação simplificada das integrações realizadas até o Pull Request #7.

```mermaid
flowchart TD
    A[Main inicial] --> B[PR 1]
    B --> C[PR 2]
    C --> D[PR 3]
    D --> E[PR 4]
    E --> F[PR 5]
    F --> G[PR 6]
    G --> H[PR 7]
    H --> I[Main consolidada]

    B1[docs/github-flow] --> B
    C1[docs/padronizacao-flowdetail] --> C
    D1[docs/visao-geral-escopo] --> D
    E1[docs/evidencias-git] --> E
    F1[docs/complementa-fluxo-git] --> F
    G1[docs/atualizacao-documentacao-base] --> G
    H1[docs/revisao-requisitos-regras] --> H
```

O diagrama possui finalidade explicativa e não representa integralmente o grafo de commits do Git.

O histórico real poderá ser consultado mediante:

```bash
git log --graph --oneline --all --decorate
```

## 9. Comandos Git utilizados

| Comando | Finalidade |
|---|---|
| `git status` | Verificar o estado do repositório. |
| `git branch` | Listar branches locais. |
| `git branch -a` | Listar branches locais e remotas. |
| `git branch -vv` | Consultar branches, commits e vínculos remotos. |
| `git switch main` | Alternar para a branch principal. |
| `git switch -c nome-da-branch` | Criar e acessar uma nova branch. |
| `git pull origin main` | Atualizar a branch principal local. |
| `git diff` | Inspecionar alterações. |
| `git diff --check` | Identificar determinados problemas de formatação. |
| `git diff --stat` | Consultar estatísticas das alterações. |
| `git add` | Preparar arquivos para o commit. |
| `git diff --cached --check` | Verificar problemas de formatação nas alterações preparadas. |
| `git diff --cached --stat` | Consultar estatísticas das alterações preparadas. |
| `git commit -m` | Registrar alterações com uma mensagem. |
| `git push -u origin nome-da-branch` | Publicar uma branch e configurar seu rastreamento. |
| `git log --oneline -5` | Consultar os cinco registros mais recentes do histórico resumido. |
| `git show --stat HEAD` | Consultar informações e estatísticas do último commit. |

Os comandos foram utilizados durante as atividades de organização, alteração, verificação e publicação da documentação.

## 10. Evidência prática de execução

Esta seção apresenta registros selecionados da execução do Git durante a consolidação dos requisitos e das regras de negócio.

Os trechos foram selecionados das saídas do terminal, omitindo informações não necessárias à demonstração.

### 10.1. Criação da branch

Comando executado:

```bash
git switch -c docs/revisao-requisitos-regras
```

Resultado:

```text
Switched to a new branch 'docs/revisao-requisitos-regras'
```

Evidência demonstrada: criação de uma branch específica para uma atividade documental.

### 10.2. Verificação das alterações

Comandos executados:

```bash
git status
git diff --check
git diff --stat
```

Resultado selecionado:

```text
On branch docs/revisao-requisitos-regras

Changes not staged for commit:
        modified: Docs/03-especificacao-requisitos.md
        modified: Docs/04-regras-negocio.md

2 files changed, 902 insertions(+), 300 deletions(-)
```

O comando `git diff --check` não apresentou erros na saída registrada.

Evidência demonstrada: identificação dos arquivos modificados e inspeção das alterações antes do commit.

### 10.3. Registro do commit

Mensagem utilizada:

```text
docs: consolida requisitos e regras de negócio do FlowDetail
```

Registro no histórico:

```text
9f02154 (HEAD -> docs/revisao-requisitos-regras)
docs: consolida requisitos e regras de negócio do FlowDetail
```

A apresentação acima separa visualmente o identificador e a mensagem do commit.

A verificação do estado do repositório apresentou:

```text
nothing to commit, working tree clean
```

Evidência demonstrada: registro das alterações e confirmação da ausência de modificações locais pendentes naquele momento.

### 10.4. Publicação da branch

Comando executado:

```bash
git push -u origin docs/revisao-requisitos-regras
```

Resultado selecionado:

```text
[new branch] docs/revisao-requisitos-regras -> docs/revisao-requisitos-regras
```

A operação também estabeleceu o rastreamento da branch remota correspondente.

Evidência demonstrada: publicação das alterações no GitHub.

### 10.5. Integração por Pull Request

| Informação | Registro |
|---|---|
| Pull Request | #7 |
| Branch de origem | docs/revisao-requisitos-regras |
| Branch de destino | main |
| Commit integrado | `9f02154` |
| Merge commit | `dfb62b3` |
| Situação | Merged |

Evidência:

https://github.com/kchristian08/FlowDetail/pull/7

Evidência demonstrada: integração das alterações mediante Pull Request.

### 10.6. Sincronização da branch principal

Comandos executados:

```bash
git switch main
git pull origin main
git status
```

Resultado selecionado da verificação posterior:

```text
Already on 'main'
Your branch is up to date with 'origin/main'.

Already up to date.

On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Evidência demonstrada: sincronização da branch principal local com o repositório remoto.

## 11. Indicadores do versionamento

Os indicadores abaixo consideram as atividades documentadas até o encerramento do Pull Request #7.

| Indicador | Quantidade |
|---|---|
| Branch principal | 1 |
| Branches de trabalho associadas aos PRs registrados | 7 |
| Commits principais de trabalho registrados | 7 |
| Pull Requests integrados registrados | 7 |
| Merge commits associados aos PRs registrados | 7 |

Os indicadores não representam necessariamente a quantidade total de commits ou branches existentes no repositório.

Também não representam uma medida de produtividade ou de qualidade do software.

Sua finalidade consiste em demonstrar a aplicação prática e rastreável do fluxo de versionamento.

## 12. Evolução documental

A tabela apresenta os documentos existentes na branch principal após a integração do Pull Request #7.

| Documento | Situação no marco registrado |
|---|---|
| README.md | Atualizado. |
| Docs/01-visao-geral.md | Atualizado para a versão 1.1. |
| Docs/02-escopo.md | Atualizado para a versão 1.1. |
| Docs/03-especificacao-requisitos.md | Atualizado para a versão 0.4. |
| Docs/04-regras-negocio.md | Atualizado para a versão 0.2. |
| Docs/10-fluxo-git.md | Existente e em revisão para a versão 1.1. |
| Docs/11-evidencias-git.md | Existente e em revisão para a versão 1.1. |

A atualização dos documentos 10 e 11 constitui uma atividade posterior ao marco histórico utilizado nesta versão.

O respectivo Pull Request somente deverá ser registrado como integrado após a confirmação de seu merge.

## 13. Relação com os critérios de avaliação

| Critério | Pontuação máxima | Evidências relacionadas |
|---|---|---|
| Aplicação do fluxo de trabalho | 50 | Branches específicas, commits, publicação, Pull Requests e merges. |
| Justificativa da escolha do fluxo | 15 | Documento DOC-DF-10, especialmente a justificativa e a comparação de estratégias. |
| Documentação | 15 | README e documentos técnicos do projeto. |
| Histórico de desenvolvimento | 10 | Commits, mensagens padronizadas e registros de integração. |
| Evidências e apresentação | 10 | Links do GitHub, registros do terminal e demonstração do fluxo. |
| Total | 100 | — |

A tabela relaciona as evidências disponíveis aos critérios da atividade.

A pontuação indicada representa a distribuição máxima dos critérios, não uma nota atribuída ao projeto.

A avaliação permanece sob responsabilidade do professor.

## 14. Roteiro para demonstração prática

Durante a apresentação do projeto, poderão ser demonstrados os seguintes elementos:

1. Apresentação do repositório FlowDetail.
2. Explicação do objetivo do sistema.
3. Justificativa da escolha do GitHub Flow.
4. Apresentação da organização das branches.
5. Consulta ao histórico de commits.
6. Demonstração dos Pull Requests realizados.
7. Inspeção dos arquivos modificados em um Pull Request.
8. Identificação dos merge commits.
9. Demonstração da sincronização do ambiente local.
10. Apresentação da documentação produzida.

Comandos sugeridos para demonstração:

```bash
git status
git branch -a
git branch -vv
git log --oneline -15
git log --graph --oneline --all --decorate
```

Os comandos sugeridos deverão ser executados durante a preparação ou apresentação, conforme necessário.

## 15. Limitações das evidências

Até o marco histórico registrado nesta versão, as atividades apresentadas estão concentradas na organização e consolidação da documentação.

Os registros não demonstram, por si só, a implementação das funcionalidades do FlowDetail.

A documentação dos requisitos e dos critérios de aceitação também não constitui evidência de que os requisitos tenham sido implementados ou testados.

As evidências de desenvolvimento do código-fonte, dos testes e da execução do sistema deverão ser acrescentadas conforme essas atividades forem efetivamente realizadas.

## 16. Manutenção das evidências

Este documento deverá ser atualizado periodicamente durante o desenvolvimento do projeto.

Poderão ser incorporados:

- Novos commits relevantes.
- Novos Pull Requests integrados.
- Branches de implementação.
- Evidências de correções.
- Resultados de testes.
- Registros de execução do protótipo.
- Versões do sistema.
- Evidências de instalação e utilização.

Somente atividades efetivamente realizadas deverão ser apresentadas como concluídas.

Os registros deverão preservar a correspondência com o histórico do repositório.

## 17. Links para consulta

| Recurso | Endereço |
|---|---|
| Repositório | https://github.com/kchristian08/FlowDetail |
| Branches | https://github.com/kchristian08/FlowDetail/branches |
| Histórico da main | https://github.com/kchristian08/FlowDetail/commits/main/ |
| Pull Requests | https://github.com/kchristian08/FlowDetail/pulls |
| Documentação | https://github.com/kchristian08/FlowDetail/tree/main/Docs |

## 18. Considerações finais

A utilização do Git e GitHub permitiu organizar as alterações do FlowDetail de maneira incremental e rastreável.

A adoção do GitHub Flow possibilitou separar as atividades em branches, registrar alterações por meio de commits, revisar documentos e integrar os resultados à branch principal mediante Pull Requests.

As evidências apresentadas demonstram a aplicação prática do controle de versões durante a etapa de organização documental.

O mesmo fluxo deverá ser utilizado durante a implementação do protótipo e das futuras funcionalidades do sistema.


## 18.1. Evidências complementares da implementação da Beta 1.0

Após a consolidação da documentação inicial, o desenvolvimento avançou para a implementação de um protótipo funcional do FlowDetail.

A implementação foi realizada incrementalmente, utilizando Python, Flask, HTML, CSS, JavaScript e SQLite.

### 18.1.1. Branches e Pull Requests complementares

| PR | Branch | Merge commit |
|---|---|---|
| [#8](https://github.com/kchristian08/FlowDetail/pull/8) | docs/atualizacao-evidencias-git | `7c243e1` |
| [#9](https://github.com/kchristian08/FlowDetail/pull/9) | feat/estrutura-inicial | `4991f77` |
| [#10](https://github.com/kchristian08/FlowDetail/pull/10) | feat/interface-inicial | `b5080cd` |
| [#11](https://github.com/kchristian08/FlowDetail/pull/11) | feat/banco-de-dados | `6c732b8` |
| [#12](https://github.com/kchristian08/FlowDetail/pull/12) | feat/cadastro-servicos | `0fcdf67` |
| [#13](https://github.com/kchristian08/FlowDetail/pull/13) | feat/gerenciamento-servicos | `8aba871` |
| [#14](https://github.com/kchristian08/FlowDetail/pull/14) | fix/mensagem-exclusao | `91d9505` |
| [#15](https://github.com/kchristian08/FlowDetail/pull/15) | test/validacao-prototipo | `fbfb2b6` |

### 18.1.2. Histórico complementar de commits

| Commit | Mensagem | PR |
|---|---|---|
| `2aa1646` | docs: atualiza fluxo e evidências de Git e GitHub | #8 |
| `d629f4b` | chore: configura estrutura inicial do projeto | #9 |
| `ecba4f0` | feat: inicializa aplicação Flask | #9 |
| `e4351b5` | feat: adiciona página inicial do FlowDetail | #10 |
| `ca5dae4` | style: adiciona estilização básica da interface | #10 |
| `ff99bcf` | feat: configura conexão com banco SQLite | #11 |
| `5f74a82` | feat: adiciona estrutura da tabela de serviços | #11 |
| `28c70cc` | feat: implementa cadastro de serviços | #12 |
| `56e45d1` | feat: implementa listagem de serviços | #12 |
| `2069d60` | feat: implementa edição de serviços | #13 |
| `eba5520` | feat: implementa exclusão de serviços | #13 |
| `b026bdb` | feat: adiciona confirmação de exclusão | #13 |
| `f2b53ee` | fix: corrige exibição da mensagem de exclusão | #14 |
| `d747ef9` | test: adiciona testes do módulo de serviços | #15 |

### 18.1.3. Evolução da implementação

```mermaid
flowchart TD
    A["PR #8 — Atualização das evidências"] --> B["PR #9 — Estrutura inicial"]
    B --> C["PR #10 — Interface HTML e CSS"]
    C --> D["PR #11 — Banco de dados SQLite"]
    D --> E["PR #12 — Cadastro e listagem"]
    E --> F["PR #13 — Edição, exclusão e JavaScript"]
    F --> G["PR #14 — Correção da mensagem"]
    G --> H["PR #15 — Testes automatizados"]
    H --> I["Beta 1.0 — Protótipo validado"]
```

### 18.1.4. Evidência de resolução de problemas com Git

Durante a implementação do módulo de serviços, o commit de edição foi registrado incorretamente na branch main local.

O comando git status apresentou:

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
```

A análise do histórico identificou:

```text
2069d60 (HEAD -> main) feat: implementa edição de serviços
0fcdf67 (origin/main, feat/gerenciamento-servicos)
```

As alterações relacionadas à exclusão de serviços ainda estavam na área de preparação.

Para corrigir o posicionamento do commit, foram utilizados os comandos:

```powershell
git branch -f feat/gerenciamento-servicos 2069d60
git switch feat/gerenciamento-servicos
git branch -f main origin/main
```

Após a correção, as referências apresentaram a seguinte configuração:

```text
feat/gerenciamento-servicos 2069d60
main                        0fcdf67
```

O commit foi publicado na branch correta:

```powershell
git push origin feat/gerenciamento-servicos
```

Em seguida, as alterações referentes à exclusão foram registradas em um novo commit.

O procedimento preservou:

- O commit original de edição.
- As alterações preparadas da exclusão.
- A integridade da branch principal.
- O histórico remoto.
- A estratégia GitHub Flow.

Não foi necessário utilizar git reset --hard nem realizar push forçado.

### 18.1.5. Evidência de correção de software

Após a integração do CRUD completo, foi identificado um problema na exibição da mensagem de sucesso da exclusão.

A condição responsável pela mensagem estava incorretamente aninhada na condição de atualização de serviços.

A correção foi realizada na branch fix/mensagem-exclusao e registrada no commit:

```text
f2b53ee fix: corrige exibição da mensagem de exclusão
```

O teste executado retornou:

```text
Teste OK - Mensagem de exclusao
```

A alteração foi integrada por meio do Pull Request #14.

### 18.1.6. Evidências de testes automatizados

O arquivo tests/test_servicos.py foi implementado utilizando unittest e o cliente de testes do Flask.

Os testes utilizam bancos SQLite temporários, independentes do banco de desenvolvimento.

Comando executado:

```powershell
python -m unittest discover -s tests -v
```

Resultado registrado em 15/12/2026:

```text
test_arquivos_estaticos ... ok
test_cadastro_invalido ... ok
test_cadastro_servico ... ok
test_edicao_invalida ... ok
test_edicao_servico ... ok
test_exclusao_por_get ... ok
test_exclusao_servico ... ok
test_listagem_servicos ... ok
test_listagem_vazia ... ok
test_pagina_inicial ... ok
test_servico_inexistente ... ok
test_vinculacao_javascript ... ok

----------------------------------------------------------------------
Ran 12 tests in 1.492s

OK
```

| Indicador | Resultado |
|---|---:|
| Testes executados | 12 |
| Testes aprovados | 12 |
| Falhas | 0 |
| Erros | 0 |
| Taxa de aprovação | 100% |
| Tempo de execução | 1,492 s |

Os resultados demonstram a aprovação dos cenários automatizados previstos para o módulo de serviços.

A interação com a confirmação de exclusão em JavaScript foi verificada manualmente, conforme registrado no Pull Request #13.

### 18.1.7. Indicadores consolidados

Os indicadores abaixo consideram os registros até a integração do Pull Request #15.

| Indicador | Quantidade |
|---|---:|
| Pull Requests integrados | 15 |
| Branches de trabalho associadas | 15 |
| Commits principais registrados | 21 |
| Merge commits associados | 15 |
| Commits da fase de implementação e validação | 13 |
| Testes automatizados aprovados | 12 |
| Operações do CRUD implementadas | 4 |

A atualização final do README também foi registrada na branch docs/versao-beta:

```text
c48caea docs: atualiza README e instruções de execução
```

Esse commit pertence à etapa de encerramento documental, posterior ao recorte dos indicadores apresentados.

### 18.1.8. Relação com a avaliação da dependência

| Critério | Evidências apresentadas |
|---|---|
| Fluxo de trabalho | Aplicação prática do GitHub Flow, branches específicas e Pull Requests. |
| Justificativa da estratégia | Fundamentação registrada no documento DOC-DF-10. |
| Documentação | README, requisitos, regras de negócio, escopo e documentos de versionamento. |
| Histórico | Commits incrementais, integrações e correções rastreáveis. |
| Evidências e apresentação | Histórico público, registros do terminal, testes e resolução de problemas. |

### 18.1.9. Considerações finais da Beta 1.0

A utilização do Git e GitHub esteve presente durante as etapas de documentação, implementação, correção e validação do FlowDetail.

A versão Beta 1.0 contempla um módulo funcional de gerenciamento de serviços, desenvolvido incrementalmente e integrado à branch principal mediante Pull Requests.

As evidências registradas demonstram a aplicação prática dos conhecimentos de controle de versões abordados na disciplina de Tópicos Específicos I.

O desenvolvimento dos demais módulos será realizado posteriormente, no contexto da evolução acadêmica e técnica do projeto.

## 19. Histórico de versões

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | — | Registro inicial das evidências de utilização do Git e GitHub. |
| 1.1 | 12/12/2026 | Consolidação das evidências até o Pull Request #7, atualização do histórico, inclusão de registros do terminal, indicadores e relação com os critérios acadêmicos. |
| 1.2 | 15/12/2026 | Consolidação das evidências da Beta 1.0, Pull Requests até o PR #15, histórico complementar de commits, resolução de problemas e resultados dos testes automatizados. |

---

**Status:** documento de evidências em atualização contínua.
