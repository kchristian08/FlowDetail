# 11 — Evidências da Utilização do Git e GitHub

## 1. Objetivo

Este documento reúne os registros das atividades realizadas com Git e GitHub durante a organização e documentação do projeto FlowDetail.

O objetivo é demonstrar a aplicação prática do controle de versão, da utilização de branches, da criação de commits e da integração de alterações por meio de Pull Requests.

## 2. Estratégia de trabalho

O projeto adotou o GitHub Flow, utilizando a branch `main` como referência principal e branches específicas para desenvolver alterações na documentação.

As alterações foram publicadas no GitHub por meio de commits e submetidas à integração através de Pull Requests.

## 3. Branches utilizadas

| Branch | Finalidade |
|---|---|
| `main` | Branch principal do projeto. |
| `docs/github-flow` | Documentação do fluxo de trabalho com Git e GitHub. |
| `docs/padronizacao-flowdetail` | Padronização da nomenclatura e dos caminhos da documentação. |
| `docs/visao-geral-escopo` | Criação dos documentos de visão geral e escopo. |

## 4. Commits realizados

| Hash | Mensagem |
|---|---|
| `5a9f8d1` | docs: documenta fluxo de trabalho GitHub Flow |
| `d91131d` | docs: padroniza nome e diretório da documentação |
| `6ce5ba7` | docs: adiciona visão geral e escopo do FlowDetail |

Esses commits registram alterações específicas realizadas durante a organização do projeto.

## 5. Pull Requests integrados

Foram criados e integrados três Pull Requests à branch `main`.

### PR #1 — Documentação do GitHub Flow

- Branch: `docs/github-flow`
- Commit principal: `5a9f8d1`
- Merge: `7a31391`
- Resultado: integração do documento `Docs/10-fluxo-git.md`.

### PR #2 — Padronização do projeto

- Branch: `docs/padronizacao-flowdetail`
- Commit principal: `d91131d`
- Merge: `3a3ad55`
- Resultado: padronização do nome FlowDetail e do diretório `Docs/` nos documentos existentes.

### PR #3 — Visão geral e escopo

- Branch: `docs/visao-geral-escopo`
- Commit principal: `6ce5ba7`
- Merge: `60e1559`
- Resultado: inclusão dos documentos `Docs/01-visao-geral.md` e `Docs/02-escopo.md`.

## 6. Comandos Git utilizados

Os principais comandos utilizados durante o trabalho foram:

| Comando | Finalidade |
|---|---|
| `git status` | Verificar o estado do repositório. |
| `git branch -a` | Listar branches locais e remotas. |
| `git switch main` | Alternar para a branch principal. |
| `git switch -c nome-da-branch` | Criar uma branch e alternar para ela. |
| `git pull origin main` | Atualizar a branch local com as alterações remotas. |
| `git add` | Preparar arquivos para o commit. |
| `git diff` | Visualizar alterações nos arquivos. |
| `git diff --check` | Verificar problemas de espaços e formatação no diff. |
| `git commit -m "mensagem"` | Registrar alterações no histórico. |
| `git push -u origin nome-da-branch` | Publicar uma branch no GitHub. |
| `git log --oneline` | Consultar o histórico resumido de commits. |

## 7. Verificação do repositório

Na conferência realizada em 12/12/2026, foram executados comandos para verificar o estado do repositório, as branches e o histórico de commits.

O resultado confirmou:

- A branch atual era `main`.
- A branch local estava sincronizada com `origin/main`.
- Não existiam alterações pendentes.
- O diretório de trabalho estava limpo.
- Os três Pull Requests estavam integrados à branch principal.

## 8. Considerações finais

A utilização do Git e do GitHub permitiu organizar as alterações do FlowDetail de maneira incremental e rastreável.

A adoção do GitHub Flow possibilitou separar as atividades em branches, registrar alterações por meio de commits e integrar os resultados à branch principal utilizando Pull Requests.

O histórico do repositório e os registros apresentados neste documento demonstram a aplicação prática dessas ferramentas durante a organização do projeto.