# Fluxo de Trabalho com Git e GitHub

## 1. Identificação do projeto

O FlowDetail é um projeto de sistema web voltado à gestão de serviços de estética automotiva. Sua proposta é auxiliar no gerenciamento de clientes, veículos, serviços, agendamentos, orçamentos e movimentações financeiras.

O projeto é desenvolvido individualmente e encontra-se em fase de planejamento e organização da documentação. O Git e o GitHub são utilizados para controlar as alterações, manter o histórico de desenvolvimento e organizar o processo de versionamento por meio de branches e Pull Requests.

## 2. Estratégia adotada

O projeto FlowDetail utiliza o **GitHub Flow** como estratégia de gerenciamento de versões.

A escolha desse fluxo considera as características atuais do projeto, que é desenvolvido individualmente e encontra-se em fase inicial de planejamento e organização da documentação.

O GitHub Flow apresenta uma estrutura simples, baseada em uma branch principal e branches específicas para cada alteração. Esse modelo permite manter as mudanças organizadas, registrar o histórico por meio de commits e revisar as alterações antes de integrá-las à branch principal, utilizando Pull Requests.

Além disso, o fluxo é adequado ao estágio atual do FlowDetail, pois não existe, neste momento, necessidade de manter branches específicas para preparação de versões ou lançamentos do software.

## 3. Branch principal

A branch `main` representa a linha principal de desenvolvimento do repositório, reunindo as alterações que foram revisadas e integradas por meio de Pull Requests.

Novas alterações devem ser desenvolvidas em branches específicas, evitando realizar modificações diretamente na `main`.

## 4. Criação de branches

Cada alteração deve ser desenvolvida em uma branch própria, criada a partir da versão atualizada da `main`.

Para organizar as branches, o projeto utiliza e prevê os seguintes prefixos, conforme o tipo de alteração:

- `docs/`: alterações na documentação.
- `feat/`: implementação de funcionalidades.
- `fix/`: correção de problemas.
- `refactor/`: reorganização do código sem alterar seu comportamento.

Até o momento, foram utilizadas branches com o prefixo `docs/`, pois o desenvolvimento está concentrado na organização da documentação. Os demais prefixos estão definidos para utilização nas próximas etapas do projeto.

Exemplo de criação de uma branch para documentação:

```bash
git switch main
git pull origin main
git switch -c docs/nome-da-alteracao
```

Essa organização facilita a identificação do objetivo de cada branch e mantém as alterações separadas até sua integração.

## 5. Commits

Os commits devem representar alterações reais e específicas, utilizando mensagens claras e objetivas que permitam compreender o propósito de cada mudança.

O projeto adota o seguinte padrão de mensagens:

`tipo: descrição da alteração`

Exemplos:

- `docs: adiciona especificação de requisitos`
- `feat: implementa cadastro de clientes`
- `fix: corrige validação de agendamento`

As alterações devem ser registradas em commits de acordo com o trabalho realizado, evitando concentrar mudanças diferentes em um único registro.

## 6. Publicação das alterações

Após realizar as alterações e verificar os arquivos modificados, elas devem ser registradas em commits e enviadas ao GitHub.

Comandos utilizados:

```bash
git add .
git commit -m "tipo: descrição da alteração"
git push -u origin nome-da-branch
```

O parâmetro `-u` configura o rastreamento da branch remota na primeira publicação, facilitando as próximas operações de envio e sincronização.

## 7. Pull Request

Depois de publicar a branch, deve ser aberto um Pull Request (PR) no GitHub, solicitando a integração das alterações à `main`.

O Pull Request deve apresentar:

- Título objetivo.
- Descrição das alterações realizadas.
- Justificativa da mudança.
- Verificações realizadas antes da integração.

Antes do merge, os arquivos modificados devem ser revisados para verificar possíveis erros, alterações indevidas e conflitos.

No contexto do desenvolvimento individual, essa revisão é realizada pelo próprio autor antes da integração.

## 8. Integração e atualização

Após a revisão das alterações, o Pull Request pode ser integrado à `main` por meio de merge.

Em seguida, a branch de trabalho pode ser excluída, caso não seja mais necessária.

Para continuar o desenvolvimento, a branch local principal deve ser atualizada com as alterações disponíveis no repositório remoto:

```bash
git switch main
git pull origin main
```

Esse procedimento mantém a versão local sincronizada com a versão principal do repositório remoto.

## 9. Adaptações do fluxo adotado

O projeto utiliza a estrutura principal do GitHub Flow, mantendo uma branch principal, branches específicas para alterações e integração por meio de Pull Requests.

Como o FlowDetail é desenvolvido individualmente, não há outro integrante responsável pela revisão dos Pull Requests. Por isso, o próprio autor realiza a conferência dos arquivos, commits e alterações antes de executar o merge. Essa adaptação mantém a etapa de revisão do GitHub Flow, respeitando a realidade de um projeto individual.

Também são utilizados prefixos como `docs/`, `feat/`, `fix/` e `refactor/` para identificar a finalidade das branches. Essa convenção complementa a organização do fluxo, sem modificar sua estrutura principal.

Essas adaptações foram adotadas considerando as características e a organização do desenvolvimento do FlowDetail.

## 10. Exemplos de aplicação no repositório

A aplicação do GitHub Flow pode ser observada no histórico do repositório FlowDetail, por meio das branches criadas, dos commits registrados e dos Pull Requests integrados à branch principal.

Os seguintes exemplos demonstram sua utilização prática:

| Pull Request | Branch utilizada | Alteração realizada |
|---|---|---|
| #1 | `docs/github-flow` | Documentação do fluxo GitHub Flow. |
| #2 | `docs/padronizacao-flowdetail` | Padronização do nome do projeto e do diretório de documentação. |
| #3 | `docs/visao-geral-escopo` | Inclusão dos documentos de visão geral e escopo. |
| #4 | `docs/evidencias-git` | Inclusão do documento de evidências de utilização do Git e GitHub. |

Os quatro Pull Requests foram integrados à branch `main`, permitindo acompanhar as alterações e sua evolução no histórico do GitHub.

Esses registros podem ser consultados no repositório:

https://github.com/kchristian08/FlowDetail

## 11. Histórico de desenvolvimento

O histórico de commits e os Pull Requests do GitHub são utilizados para acompanhar a evolução do projeto, identificar alterações e documentar o processo de desenvolvimento.

As mensagens dos commits seguem um padrão que identifica o tipo e o objetivo da alteração, enquanto as branches permitem separar as atividades antes de sua integração à `main`.

A utilização desses recursos possibilita consultar as mudanças realizadas e verificar como o fluxo de trabalho foi aplicado ao longo da organização do projeto.

## 12. Referências

GIT. **Git Documentation**. Disponível em: https://git-scm.com/. Acesso em: 19 out. 2026.

CHACON, Scott; STRAUB, Ben. **Pro Git**. 2. ed. Apress, 2014. Disponível em: https://git-scm.com/book/en/v2. Acesso em: 19 out. 2026.

**Gerenciando Branches com Git-flow, GitHub Flow e TBD**. Engenharia de Software Moderna. Disponível em: https://engsoftmoderna.info/artigos/gitflow.html. Acesso em: 19 out. 2026.