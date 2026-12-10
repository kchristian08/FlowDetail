# FlowDetail — Regras de Negócio

**Identificador:** DOC-DF-04  
**Versão:** 0.1  
**Status:** Minuta para validação  
**Data:** 08/12/2026

---

## 1. Objetivo

Este documento reúne as regras de negócio que orientam o funcionamento do FlowDetail. As regras descrevem restrições, cálculos e comportamentos que o sistema deverá respeitar, independentemente das tecnologias utilizadas na implementação.

As regras foram elaboradas a partir das decisões já confirmadas para o projeto. Pontos ainda não definidos estão identificados na seção 7 e não devem ser tratados como decisões aprovadas.

## 2. Contexto do sistema

O FlowDetail é um sistema web inicialmente destinado à administração de uma única estética automotiva, operado pelo proprietário. O escopo previsto inclui cadastro de clientes, veículos e serviços, agendamentos, orçamentos e controle financeiro.

A primeira implantação foi planejada para uso local. A escolha definitiva da arquitetura, das tecnologias e dos mecanismos de segurança ainda deverá ser validada durante o planejamento técnico.

## 3. Regras de negócio

### 3.1. Usuário e acesso

| ID | Regra |
|---|---|
| RN001 | O sistema será utilizado por um único usuário: o proprietário do negócio. |
| RN002 | O acesso às funcionalidades administrativas deverá exigir autenticação por login. |
| RN003 | As informações administrativas não poderão ser acessadas por uma sessão não autenticada. |

### 3.2. Clientes e veículos

| ID | Regra |
|---|---|
| RN004 | Um veículo deverá estar vinculado a um cliente cadastrado. |
| RN005 | Um cliente poderá possuir um ou mais veículos cadastrados. |
| RN006 | Um agendamento deverá estar vinculado a um cliente cadastrado. |
| RN007 | Durante a criação de um agendamento, deverá ser possível cadastrar rapidamente um novo cliente sem abandonar o processo. |
| RN008 | O cadastro rápido deverá criar o registro do cliente antes de vinculá-lo ao agendamento. |

### 3.3. Serviços e agendamentos

| ID | Regra |
|---|---|
| RN009 | Todo agendamento deverá possuir pelo menos um serviço. |
| RN010 | Um agendamento poderá conter vários serviços. |
| RN011 | A duração total prevista do agendamento será calculada pela soma das durações dos serviços selecionados. |
| RN012 | O horário final previsto será calculado a partir do horário inicial e da duração total dos serviços. |
| RN013 | O sistema deverá verificar a disponibilidade do período antes de confirmar um agendamento. |
| RN014 | Dois agendamentos não poderão ocupar períodos de tempo sobrepostos. |
| RN015 | A verificação de conflito deverá considerar o intervalo completo do agendamento, e não apenas seu horário inicial. |
| RN016 | Cada serviço deverá possuir uma duração cadastrada para que possa ser utilizado no cálculo do agendamento. |
| RN017 | Os preços considerados nos itens do agendamento deverão ser preservados como valores registrados naquele agendamento, evitando que alterações posteriores no cadastro do serviço modifiquem registros anteriores. |

**Exemplo de conflito:** se um agendamento ocupar o período das 08h às 09h30, outro agendamento que comece às 09h e termine às 10h deverá ser impedido.

**Observação:** a regra de soma das durações considera os serviços executados sequencialmente. Caso o negócio adote execução simultânea de etapas, essa regra deverá ser revista e documentada.

### 3.4. Orçamentos

| ID | Regra |
|---|---|
| RN018 | Todo orçamento deverá conter pelo menos um serviço ou item. |
| RN019 | O valor total do orçamento deverá corresponder à soma dos valores de seus itens, considerando quantidades e eventuais ajustes explicitamente registrados. |
| RN020 | O sistema deverá permitir a geração do orçamento em formato textual. |
| RN021 | O sistema deverá permitir a exportação do orçamento em PDF. |
| RN022 | Os preços registrados em um orçamento deverão ser preservados como fotografia dos valores no momento de sua emissão, mesmo que o cadastro dos serviços seja alterado posteriormente. |
| RN023 | O sistema deverá manter o histórico de orçamentos para consulta posterior. |

### 3.5. Financeiro

| ID | Regra |
|---|---|
| RN024 | O sistema deverá permitir o registro manual de receitas e despesas. |
| RN025 | O sistema deverá identificar a origem de cada lançamento financeiro: manual ou automático. |
| RN026 | Quando um serviço for marcado como concluído, o sistema deverá gerar automaticamente um lançamento de receita com status **Pendente**. |
| RN027 | A conclusão do serviço não deverá ser interpretada como confirmação de recebimento do pagamento. |
| RN028 | Quando o pagamento for confirmado, o lançamento correspondente deverá ser atualizado para o status **Recebido**. |
| RN029 | O sistema deverá registrar a data de confirmação do pagamento. |
| RN030 | Cada serviço concluído deverá gerar, no máximo, um lançamento automático de receita correspondente. |
| RN031 | Um lançamento automático deverá manter referência ao serviço ou evento que o originou. |
| RN032 | Receitas pendentes deverão ser apresentadas separadamente das receitas recebidas. |
| RN033 | O saldo financeiro realizado deverá considerar receitas recebidas e despesas registradas, sem somar receitas ainda pendentes como dinheiro recebido. |
| RN034 | Despesas serão registradas manualmente, salvo se uma regra de automação específica for definida posteriormente. |

**Exemplo do fluxo de receita automática:**

1. Um serviço de R$ 150,00 é marcado como concluído.
2. O sistema cria um lançamento de R$ 150,00 com status **Pendente**.
3. O pagamento é confirmado pelo proprietário.
4. O lançamento passa para **Recebido**, com a data da confirmação.

O lançamento deve ser atualizado, e não duplicado, quando o pagamento for confirmado.

### 3.6. Backups

| ID | Regra |
|---|---|
| RN035 | O sistema deverá oferecer uma operação para gerar backup manualmente. |
| RN036 | O sistema deverá realizar backups automáticos conforme uma periodicidade configurada ou definida no projeto. |
| RN037 | O sistema deverá permitir a restauração dos dados a partir de um backup válido. |
| RN038 | A restauração deverá substituir ou recuperar os dados conforme o procedimento de restauração definido, com aviso ao usuário antes de uma operação que possa sobrescrever informações atuais. |

## 4. Definições e conceitos

| Termo | Definição no projeto |
|---|---|
| Agendamento | Reserva de um intervalo de tempo para a execução de um ou mais serviços. |
| Duração do serviço | Tempo previsto, cadastrado para cada serviço. |
| Duração do agendamento | Soma das durações dos serviços selecionados. |
| Conflito de horário | Sobreposição entre o intervalo de um agendamento novo e o intervalo de outro agendamento existente. |
| Receita pendente | Valor associado a um serviço concluído cujo pagamento ainda não foi confirmado no sistema. |
| Receita recebida | Valor cujo pagamento foi confirmado pelo proprietário. |
| Lançamento manual | Receita ou despesa registrada diretamente pelo proprietário. |
| Lançamento automático | Registro financeiro criado pelo sistema em resposta a um evento definido, como a conclusão de um serviço. |
| Backup | Cópia dos dados do sistema destinada à recuperação em caso de perda ou corrupção. |

## 5. Relação com outros documentos

Este documento deve ser lido em conjunto com:

- `Docs/01-visao-geral.md` — apresenta a visão e os objetivos do projeto.
- `Docs/02-escopo.md` — delimita o que está dentro e fora do escopo.
- `Docs/03-especificacao-requisitos.md` — apresenta os requisitos funcionais e não funcionais.

Os identificadores das regras de negócio devem permanecer consistentes entre os documentos. Se uma regra for alterada, os documentos relacionados deverão ser revisados.

## 6. Critérios gerais de validação

As regras poderão ser verificadas, entre outros, pelos seguintes cenários:

- Tentar criar um agendamento sem serviços: o sistema deverá impedir a confirmação.
- Selecionar mais de um serviço: o sistema deverá somar suas durações e calcular o horário final previsto.
- Criar um agendamento que se sobreponha a outro: o sistema deverá bloquear a operação.
- Alterar o preço de um serviço no cadastro: orçamentos e agendamentos antigos deverão conservar os valores previamente registrados.
- Concluir um serviço: deverá ser criado um único lançamento de receita pendente.
- Confirmar o pagamento: o lançamento existente deverá passar para recebido, sem duplicação.
- Consultar o saldo realizado: receitas pendentes não deverão ser somadas como valores recebidos.
- Restaurar um backup: o sistema deverá recuperar os dados conforme o procedimento definido e validado.

## 7. Pontos que ainda precisam ser definidos

Os itens abaixo não são decisões aprovadas. Devem ser discutidos e registrados antes da implementação das respectivas funcionalidades.

1. **Intervalo entre agendamentos:** haverá tempo adicional de preparação ou limpeza entre serviços?
2. **Horário de funcionamento:** quais dias e horários estarão disponíveis para agendamento?
3. **Alteração e cancelamento:** como serão tratados agendamentos cancelados, remarcados ou não realizados?
4. **Serviço em execução:** haverá estados intermediários, como aguardando, em andamento e concluído?
5. **Pagamento parcial:** será permitido receber parte do valor e manter o restante pendente?
6. **Formas de pagamento:** quais formas serão registradas (dinheiro, Pix, cartão etc.)?
7. **Descontos:** serão permitidos descontos por item ou no total do orçamento?
8. **Validade do orçamento:** o orçamento terá prazo de validade?
9. **Orçamento aprovado:** como um orçamento aprovado será convertido em agendamento ou serviço?
10. **Periodicidade do backup automático:** com que frequência os backups serão gerados?
11. **Destino dos backups:** onde serão armazenados e por quanto tempo serão mantidos?
12. **Proteção do backup:** os arquivos de backup serão criptografados ou protegidos por senha?
13. **Recuperação de senha:** qual será o procedimento caso o proprietário perca a senha?
14. **Exclusão de registros:** clientes, veículos, serviços e lançamentos poderão ser excluídos ou apenas inativados/cancelados?
15. **Receitas de serviços cancelados ou estornados:** como serão tratados eventuais lançamentos já gerados?

## 8. Histórico de versões

| Versão | Data | Descrição |
|---|---|---|
| 0.1 | 08/12/2026 | Primeira consolidação das regras de negócio a partir das decisões confirmadas do FlowDetail. |

---

**Status:** minuta para revisão. As regras descritas como confirmadas refletem as decisões registradas até esta versão; os pontos da seção 7 dependem de levantamento e validação.
