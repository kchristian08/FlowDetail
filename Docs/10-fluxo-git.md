
# Fluxo de Trabalho com Git e GitHub

## 1. Estratégia adotada

O projeto FlowDetail utiliza o **GitHub Flow** como estratégia de gerenciamento de versões.

Esse fluxo foi escolhido por ser simples e adequado ao desenvolvimento individual do projeto, permitindo organizar alterações em branches separadas e integrá-las à branch principal por meio de Pull Requests.

## 2. Branch principal

A branch `main` representa a versão principal e estável do projeto.

Novas alterações devem ser desenvolvidas em branches específicas, evitando realizar modificações diretamente na `main`.

## 3. Criação de branches

Cada alteração deve ser desenvolvida em uma branch própria, criada a partir da versão atualizada da `main`.

Padrão de nomenclatura:

- `docs/`: alterações na documentação.
- `feat/`: implementação de funcionalidades.
- `fix/`: correção de problemas.
- `refactor/`: reorganização do código sem alterar seu comportamento.

Exemplo:

```bash
git switch main
git pull origin main
git switch -c docs/nome-da-alteracao
```

## 4. Commits

Os commits devem representar alterações reais e específicas, utilizando mensagens claras e objetivas.

Padrão recomendado:

`tipo: descrição da alteração`

Exemplos:

- `docs: adiciona especificação de requisitos`
- `feat: implementa cadastro de clientes`
- `fix: corrige validação de agendamento`

## 5. Publicação das alterações

Após realizar e testar as alterações, elas devem ser registradas em commits e enviadas ao GitHub:

```bash
git add .
git commit -m "tipo: descrição da alteração"
git push -u origin nome-da-branch
```

O parâmetro `-u` configura o rastreamento da branch remota na primeira publicação.

## 6. Pull Request

Depois de publicar a branch, deve ser aberto um Pull Request (PR) no GitHub, solicitando a integração das alterações à `main`.

O Pull Request deve apresentar:

- Título objetivo.
- Descrição das alterações realizadas.
- Justificativa da mudança.
- Verificações realizadas antes da integração.

Antes do merge, as alterações devem ser revisadas para verificar possíveis erros e conflitos.

## 7. Integração e atualização

Após a revisão e aprovação, o Pull Request pode ser integrado à `main` por meio de merge.

Em seguida, a branch de trabalho pode ser excluída, caso não seja mais necessária.

Para continuar o desenvolvimento, a branch local principal deve ser atualizada:

```bash
git switch main
git pull origin main
```

## 8. Histórico de desenvolvimento

O histórico de commits e os Pull Requests do GitHub são utilizados para acompanhar a evolução do projeto, identificar alterações e documentar o processo de desenvolvimento.

## 9. Observação

Este documento descreve o fluxo de trabalho adotado pelo projeto. Os registros de branches, commits e Pull Requests no GitHub constituem as evidências de sua aplicação prática.