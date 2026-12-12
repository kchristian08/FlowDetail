
# FlowDetail — Regras de Negócio

| Campo | Informação |
|---|---|
| Projeto | FlowDetail |
| Identificador | DOC-DF-04 |
| Versão | 0.2 |
| Data de atualização | 12/12/2026 |
| Status | Minuta para validação |
| Instituição | IFRN — Campus Caicó |
| Curso | Técnico em Informática para Internet |

## 1. Objetivo

Este documento reúne as regras de negócio que orientam o funcionamento do FlowDetail, estabelecendo restrições, condições, cálculos e comportamentos que deverão ser respeitados durante a implementação do sistema.

O documento constitui a referência central para identificação e manutenção das regras de negócio do projeto.

A especificação de requisitos, a modelagem de dados, os casos de uso, a implementação e os testes deverão utilizar os identificadores estabelecidos neste documento.

As regras representam o entendimento atual do funcionamento do negócio. Os aspectos ainda não definidos estão registrados como pendências e não deverão ser interpretados como decisões aprovadas.

## 2. Contexto do sistema

O FlowDetail é um sistema web destinado inicialmente à administração de uma única estética automotiva, operado pelo proprietário do estabelecimento.

O escopo funcional completo contempla:

- Autenticação e controle de acesso.
- Gerenciamento de clientes e veículos.
- Gerenciamento de serviços.
- Gerenciamento de agendamentos.
- Elaboração de orçamentos.
- Controle financeiro.
- Backup e restauração dos dados.

A primeira implantação está planejada para execução em ambiente local.

Para o protótipo inicial, foram selecionadas as tecnologias Python, Flask e SQLite, complementadas por HTML, CSS e JavaScript, quando necessário.

A arquitetura definitiva e os mecanismos de segurança poderão ser revisados durante o planejamento técnico e a orientação acadêmica.

As regras de negócio deverão permanecer independentes das tecnologias utilizadas na implementação.

## 3. Convenções e identificação

Cada regra de negócio possui um identificador único, composto pelo prefixo RN seguido de uma numeração sequencial.

Exemplo: `RN001`.

Os identificadores deverão ser utilizados nos documentos relacionados, nas tarefas de desenvolvimento e nos casos de teste.

A organização das regras por módulo não altera seus identificadores.

Regras existentes não deverão ser renumeradas sem necessidade justificada. Novas regras deverão receber novos identificadores, preservando a rastreabilidade das versões anteriores.

## 4. Regras de negócio

### 4.1. Usuário e acesso

| ID | Regra |
|---|---|
| RN001 | A primeira versão funcional completa será utilizada por um único usuário administrativo: o proprietário do negócio. |
| RN002 | O acesso às funcionalidades administrativas da versão funcional completa deverá exigir autenticação por login. |
| RN003 | Na versão funcional completa, as informações administrativas não poderão ser acessadas por uma sessão não autenticada. |

A implementação dos mecanismos de autenticação deverá considerar os requisitos de segurança definidos na especificação de requisitos.

O protótipo inicial poderá ser executado em ambiente controlado antes da implementação da autenticação, exclusivamente para demonstração e testes com dados fictícios.

### 4.2. Clientes e veículos

| ID | Regra |
|---|---|
| RN004 | Cada veículo cadastrado deverá estar vinculado a um cliente cadastrado. |
| RN005 | Um cliente poderá possuir um ou mais veículos cadastrados. A obrigatoriedade de cadastrar um veículo no momento do cadastro do cliente permanece pendente de validação. |
| RN006 | Todo agendamento deverá estar vinculado a um cliente cadastrado. |
| RN007 | Durante a criação de um agendamento, deverá ser possível cadastrar rapidamente um novo cliente sem abandonar o processo. |
| RN008 | O cadastro rápido deverá criar o registro do cliente antes de vinculá-lo ao agendamento. |

A obrigatoriedade de associar um veículo específico a cada agendamento permanece pendente de validação.

Os campos obrigatórios dos cadastros e as políticas de exclusão ou inativação deverão ser definidos antes da implementação completa deste módulo.

### 4.3. Serviços e agendamentos

| ID | Regra |
|---|---|
| RN009 | Todo agendamento deverá possuir pelo menos um serviço. |
| RN010 | Um agendamento poderá conter vários serviços. |
| RN011 | A duração total prevista do agendamento será calculada pela soma das durações dos serviços selecionados, considerando inicialmente sua execução sequencial. |
| RN012 | O horário final previsto será calculado a partir do horário inicial e da duração total prevista dos serviços. |
| RN013 | O sistema deverá verificar a disponibilidade do período antes de confirmar um agendamento. |
| RN014 | Dois agendamentos ativos não poderão ocupar períodos de tempo sobrepostos. |
| RN015 | A verificação de conflito deverá considerar o intervalo completo do agendamento, e não apenas seu horário inicial. |
| RN016 | Cada serviço deverá possuir uma duração prevista cadastrada para utilização no cálculo dos agendamentos. |
| RN017 | Os preços e as durações considerados nos itens do agendamento deverão ser preservados como registros históricos, evitando que alterações posteriores no cadastro dos serviços modifiquem agendamentos anteriores. |
| RN039 | Cada agendamento deverá possuir data e período de atendimento definidos. |

#### 4.3.1. Cálculo da duração

A duração total prevista será calculada pela soma das durações dos serviços selecionados.

Exemplo:

| Serviço | Duração |
|---|---|
| Lavagem externa | 40 minutos |
| Limpeza interna | 30 minutos |
| Aplicação de cera | 20 minutos |
| Total | 90 minutos |

Caso o agendamento tenha início às 08h00, seu horário final previsto será às 09h30.

O tratamento de quantidades, serviços simultâneos e intervalos adicionais permanece pendente de validação.

#### 4.3.2. Conflitos de horário

O sistema deverá considerar todo o período ocupado por um agendamento ativo.

Exemplo:

- Agendamento existente: 08h00 às 09h30.
- Novo agendamento: 09h00 às 10h00.
- Resultado esperado: bloqueio da confirmação do novo agendamento.

A definição dos estados considerados ativos e o tratamento dos intervalos entre atendimentos deverão ser detalhados posteriormente.

#### 4.3.3. Preservação histórica

Os preços e as durações utilizados em um agendamento deverão permanecer registrados independentemente de alterações posteriores no cadastro dos serviços.

Esse comportamento tem como finalidade preservar a consistência das informações históricas.

O tratamento de alterações realizadas diretamente em um agendamento existente deverá ser definido durante o detalhamento das regras de edição e cancelamento.

### 4.4. Orçamentos

| ID | Regra |
|---|---|
| RN018 | Todo orçamento deverá conter pelo menos um serviço ou item. |
| RN019 | O valor total do orçamento deverá corresponder à soma dos valores de seus itens, considerando quantidades e eventuais ajustes explicitamente registrados, quando aplicáveis e devidamente definidos. |
| RN020 | O sistema deverá permitir a geração do orçamento em formato textual. |
| RN021 | O sistema deverá permitir a exportação do orçamento em PDF. |
| RN022 | Os preços registrados em um orçamento deverão ser preservados como valores históricos do momento de sua emissão, mesmo que o cadastro dos serviços seja alterado posteriormente. |
| RN023 | O sistema deverá manter o histórico de orçamentos para consulta posterior. |

A aplicação de descontos, a validade dos orçamentos, sua numeração e a eventual conversão em agendamentos permanecem pendentes de definição.

### 4.5. Controle financeiro

| ID | Regra |
|---|---|
| RN024 | O sistema deverá permitir o registro manual de receitas e despesas. |
| RN025 | O sistema deverá identificar a origem de cada lançamento financeiro como manual ou automática. |
| RN026 | Quando um serviço for marcado como concluído, o sistema deverá gerar automaticamente um lançamento de receita com status Pendente. |
| RN027 | A conclusão do serviço não deverá ser interpretada como confirmação de recebimento do pagamento. |
| RN028 | Quando o pagamento for confirmado, o lançamento correspondente deverá ser atualizado para o status Recebido, sem a criação de um novo lançamento para o mesmo recebimento. |
| RN029 | O sistema deverá registrar a data de confirmação do pagamento. |
| RN030 | Cada serviço concluído deverá gerar, no máximo, um lançamento automático de receita correspondente. |
| RN031 | Um lançamento automático deverá manter referência ao serviço ou evento que o originou. |
| RN032 | Receitas pendentes deverão ser apresentadas separadamente das receitas recebidas. |
| RN033 | O saldo financeiro realizado de um período deverá considerar as receitas recebidas menos as despesas registradas no período, sem incluir receitas pendentes como dinheiro recebido. |
| RN034 | Despesas serão registradas manualmente, salvo se uma regra de automação específica for definida posteriormente. |
| RN040 | Uma receita representa um valor a receber ou efetivamente recebido, conforme sua situação. |
| RN041 | Uma despesa representa uma saída financeira. |

#### 4.5.1. Fluxo da receita automática

O fluxo financeiro deverá respeitar as seguintes etapas:

1. O serviço é marcado como concluído.
2. O sistema gera automaticamente uma receita pendente.
3. O proprietário confirma o recebimento do pagamento.
4. O sistema atualiza o lançamento existente para recebido.
5. A data de confirmação do pagamento é registrada.

A confirmação do pagamento não deverá gerar um segundo lançamento financeiro para o mesmo serviço.

#### 4.5.2. Exemplo de receita automática

| Evento | Valor | Situação |
|---|---|---|
| Conclusão do serviço | R$ 150,00 | Pendente |
| Confirmação do pagamento | R$ 150,00 | Recebido |

Os dois eventos representam etapas do mesmo lançamento financeiro.

#### 4.5.3. Prevenção de duplicidade

O sistema deverá impedir que o processamento repetido de um mesmo evento de conclusão gere receitas automáticas duplicadas.

A forma de identificação do evento e sua relação com os itens de um agendamento deverá ser detalhada durante a modelagem de dados.

O comportamento da conclusão individual de serviços em agendamentos com múltiplos itens permanece pendente de definição.

#### 4.5.4. Saldo financeiro realizado

O saldo financeiro realizado deverá ser calculado conforme a seguinte expressão:

Saldo realizado = Receitas recebidas - Despesas registradas

Exemplo:

| Movimentação | Valor |
|---|---|
| Receitas recebidas | R$ 500,00 |
| Receitas pendentes | R$ 200,00 |
| Despesas registradas | R$ 150,00 |
| Saldo realizado | R$ 350,00 |

As receitas pendentes deverão ser apresentadas separadamente e não deverão aumentar o saldo realizado.

Os critérios de seleção das datas utilizadas nos relatórios financeiros permanecem pendentes de definição.

### 4.6. Backup e restauração

| ID | Regra |
|---|---|
| RN035 | O sistema deverá oferecer uma operação para gerar backup manualmente. |
| RN036 | O sistema deverá realizar backups automáticos conforme periodicidade configurada ou definida no projeto. |
| RN037 | O sistema deverá permitir a restauração dos dados a partir de um backup válido. |
| RN038 | A restauração deverá substituir ou recuperar os dados conforme o procedimento definido, apresentando um aviso ao usuário antes de operações que possam sobrescrever informações atuais. |

A periodicidade, o destino, a retenção e os mecanismos de proteção dos backups deverão ser definidos antes da implementação completa deste módulo.

### 4.7. Validação de valores monetários

| ID | Regra |
|---|---|
| RN042 | Os valores monetários registrados em serviços, orçamentos e movimentações financeiras não poderão ser negativos. |

A natureza da movimentação financeira deverá indicar se determinado valor representa uma receita ou uma despesa.

O tratamento de descontos, estornos, devoluções e outras operações de ajuste deverá ser definido em regras específicas antes de sua implementação.

## 5. Definições e conceitos

| Termo | Definição |
|---|---|
| Serviço | Atividade oferecida pelo estabelecimento, com descrição, preço e duração prevista. |
| Agendamento | Reserva de um intervalo de tempo para a execução de um ou mais serviços. |
| Item do agendamento | Registro de um serviço selecionado em determinado agendamento. |
| Duração do serviço | Tempo previsto cadastrado para cada serviço. |
| Duração do agendamento | Soma das durações dos serviços selecionados, conforme as regras aplicáveis. |
| Conflito de horário | Sobreposição entre períodos de agendamentos ativos. |
| Orçamento | Registro dos serviços ou itens e valores apresentados ao cliente. |
| Registro histórico | Informação preservada conforme os valores considerados no momento de uma operação. |
| Receita pendente | Valor associado a um serviço concluído cujo pagamento ainda não foi confirmado. |
| Receita recebida | Valor cujo pagamento foi confirmado pelo proprietário. |
| Despesa | Valor correspondente a uma saída financeira. |
| Lançamento manual | Receita ou despesa registrada diretamente pelo proprietário. |
| Lançamento automático | Registro financeiro criado pelo sistema em resposta a um evento definido. |
| Saldo realizado | Diferença entre receitas recebidas e despesas registradas no período considerado. |
| Backup | Cópia dos dados destinada à recuperação em caso de perda ou corrupção. |

## 6. Aplicabilidade ao protótipo inicial

O protótipo v0.1 terá como objetivo demonstrar a integração entre a aplicação web e o banco de dados por meio do gerenciamento de serviços.

As regras diretamente aplicáveis ao protótipo são:

| Regra | Aplicabilidade |
|---|---|
| RN016 | Registro da duração prevista dos serviços. |
| RN042 | Validação dos valores monetários dos serviços. |

As regras relacionadas à autenticação, aos clientes, aos veículos, aos agendamentos, aos orçamentos, ao financeiro e aos backups serão implementadas nas etapas posteriores.

A preservação histórica prevista na RN017 deverá ser considerada na evolução do módulo de serviços, quando forem implementados os agendamentos.

Os critérios adicionais de validação dos serviços deverão ser registrados na especificação de requisitos e no plano de testes.

O protótipo deverá utilizar dados fictícios e não deverá ser considerado adequado para utilização operacional antes da implementação dos mecanismos necessários de segurança e validação.

## 7. Rastreabilidade e relação com outros documentos

Este documento deverá ser utilizado em conjunto com:

- `README.md` — apresentação geral do projeto.
- `Docs/01-visao-geral.md` — visão geral e objetivos.
- `Docs/02-escopo.md` — delimitação do escopo.
- `Docs/03-especificacao-requisitos.md` — requisitos funcionais e não funcionais.
- `Docs/10-fluxo-git.md` — estratégia de gerenciamento de versões.
- `Docs/11-evidencias-git.md` — registros da utilização do Git e GitHub.

Os identificadores das regras deverão ser referenciados nos requisitos relacionados, evitando a manutenção de listas independentes de regras de negócio.

A tabela seguinte registra a correspondência entre os identificadores utilizados na versão 0.3 da especificação de requisitos e os identificadores consolidados neste documento.

| Identificador anterior na ERS | Identificador consolidado |
|---|---|
| RN001 | RN004 |
| RN002 | RN006 |
| RN003 | RN039 |
| RN004 | RN018 |
| RN005 | RN042 |
| RN006 | RN041 |
| RN007 | RN040 |
| RN008 | RN033 |
| RN009 | RN022 |
| RN010 | RN011 |
| RN011 | RN014 e RN015 |
| RN012 | RN009 |
| RN013 | RN006, RN007 e RN008 |
| RN014 | RN017 |
| RN015 | RN031 |
| RN016 | RN030 |
| RN017 | RN001, RN002 e RN003 |
| RN018 | RN026 e RN027 |
| RN019 | RN028 |
| RN020 | RN032 e RN033 |

A correspondência representa a consolidação das regras anteriores, considerando as complementações e as pendências registradas nesta versão.

A tabela deverá ser preservada como registro histórico da reorganização documental.

## 8. Critérios gerais de validação

| ID | Cenário | Resultado esperado | Regras relacionadas |
|---|---|---|---|
| CV-RN001 | Acessar funcionalidades administrativas sem autenticação na versão completa. | Acesso impedido. | RN002, RN003 |
| CV-RN002 | Cadastrar um veículo sem cliente vinculado. | Operação impedida. | RN004 |
| CV-RN003 | Criar um agendamento sem serviços. | Confirmação impedida. | RN009 |
| CV-RN004 | Selecionar múltiplos serviços em um agendamento. | Duração total e horário final calculados corretamente. | RN010, RN011, RN012 |
| CV-RN005 | Confirmar um agendamento com período sobreposto a outro ativo. | Confirmação impedida. | RN013, RN014, RN015 |
| CV-RN006 | Alterar preço ou duração no cadastro de um serviço. | Agendamentos anteriores preservam seus registros históricos. | RN017 |
| CV-RN007 | Alterar o preço de um serviço utilizado em orçamento anterior. | O orçamento preserva o preço registrado. | RN022 |
| CV-RN008 | Concluir um serviço. | Uma receita pendente é gerada. | RN026, RN027 |
| CV-RN009 | Processar novamente o mesmo evento de conclusão. | Nenhuma receita automática duplicada é criada. | RN030, RN031 |
| CV-RN010 | Confirmar o pagamento de uma receita pendente. | O lançamento existente passa para recebido e registra a data da confirmação. | RN028, RN029 |
| CV-RN011 | Consultar o saldo realizado com receitas pendentes. | As receitas pendentes não são contabilizadas como recebidas. | RN032, RN033 |
| CV-RN012 | Restaurar um backup válido. | Os dados são recuperados conforme o procedimento definido. | RN037, RN038 |
| CV-RN013 | Informar um valor monetário negativo. | A operação é impedida. | RN042 |
| CV-RN014 | Criar um agendamento sem data ou período definido. | Confirmação impedida. | RN039 |

Os critérios apresentados deverão ser detalhados em casos de teste específicos.

A existência de um critério de validação não significa que o teste correspondente já tenha sido executado.

## 9. Pendências de definição e validação

Os itens desta seção representam aspectos ainda não definidos integralmente.

Os identificadores abaixo são exclusivos deste documento e utilizam o prefixo PN para evitar conflitos com as pendências da especificação de requisitos.

| ID | Pendência | Descrição |
|---|---|---|
| PN001 | Intervalos entre agendamentos | Definir a necessidade de períodos adicionais de preparação ou limpeza. |
| PN002 | Horário de funcionamento | Definir dias, horários e pausas de atendimento. |
| PN003 | Alterações e cancelamentos | Definir o tratamento de agendamentos remarcados, cancelados ou não realizados. |
| PN004 | Estados dos agendamentos e serviços | Definir situações, transições permitidas, estados individuais dos serviços e quais estados dos agendamentos ocupam horários. |
| PN005 | Pagamentos parciais | Definir o tratamento de pagamentos parciais e parcelamentos. |
| PN006 | Formas de pagamento | Definir as formas de pagamento que poderão ser registradas. |
| PN007 | Descontos | Definir a aplicação de descontos por item ou sobre o valor total. |
| PN008 | Validade dos orçamentos | Definir prazos de validade. |
| PN009 | Conversão de orçamentos | Definir se e como um orçamento aprovado poderá originar um agendamento. |
| PN010 | Periodicidade dos backups | Definir a frequência dos backups automáticos. |
| PN011 | Destino e retenção dos backups | Definir local de armazenamento e período de retenção. |
| PN012 | Proteção dos backups | Definir mecanismos de proteção dos arquivos gerados. |
| PN013 | Credenciais e recuperação de acesso | Definir política de senha e recuperação de acesso. |
| PN014 | Exclusão e inativação | Definir o tratamento da exclusão de clientes, veículos, serviços e lançamentos financeiros. |
| PN015 | Cancelamentos e estornos financeiros | Definir o tratamento de receitas já geradas em operações canceladas ou estornadas. |
| PN016 | Cadastro de clientes | Definir campos obrigatórios e opcionais. |
| PN017 | Cadastro de veículos | Definir atributos obrigatórios e opcionais. |
| PN018 | Veículo no agendamento | Definir se a associação de um veículo específico será obrigatória. |
| PN019 | Quantidades e duração | Definir o impacto das quantidades e da execução simultânea de serviços sobre a duração total. |
| PN020 | Conclusão de múltiplos serviços | Definir a relação entre a conclusão individual dos serviços, a conclusão do agendamento e a geração das receitas correspondentes. |
| PN021 | Despesas e categorias | Definir campos, categorias e eventual armazenamento de comprovantes. |
| PN022 | Período financeiro | Definir as datas utilizadas na seleção das movimentações financeiras por período. |
| PN023 | Numeração e estados dos orçamentos | Definir identificação, estados e informações apresentadas nos orçamentos. |
| PN024 | Falhas de backup | Definir procedimentos para tratamento de falhas na geração e restauração dos backups. |

As pendências deverão ser analisadas e resolvidas antes da implementação das funcionalidades diretamente afetadas.

Pendências que não interfiram no protótipo inicial poderão ser detalhadas nas etapas posteriores.

Nenhuma das questões apresentadas nesta seção deverá ser interpretada como uma decisão de funcionamento já aprovada.

## 10. Controle de alterações

Qualquer inclusão, alteração ou descontinuação de uma regra de negócio deverá considerar:

1. A necessidade que motivou a alteração.
2. Os requisitos funcionais e não funcionais afetados.
3. Os impactos sobre outras regras de negócio.
4. Os impactos na modelagem de dados.
5. Os impactos na implementação.
6. Os impactos nos testes e critérios de aceitação.
7. A necessidade de atualização dos documentos relacionados.

As alterações deverão ser registradas por meio do Git e GitHub, seguindo a estratégia GitHub Flow adotada pelo projeto.

Os identificadores existentes deverão ser preservados sempre que possível.

## 11. Considerações finais

As regras de negócio estabelecidas neste documento deverão orientar a implementação e a validação das funcionalidades do FlowDetail.

A centralização das regras busca evitar inconsistências entre os documentos técnicos e facilitar a rastreabilidade durante o desenvolvimento.

As regras deverão evoluir conforme o levantamento das necessidades do negócio, a validação com o proprietário e as orientações acadêmicas recebidas.

O documento permanece em condição de minuta para validação e não representa uma especificação definitiva de todos os comportamentos do sistema.

## 12. Histórico de versões

| Versão | Data | Descrição |
|---|---|---|
| 0.1 | 08/12/2026 | Primeira consolidação das regras de negócio a partir das decisões registradas do FlowDetail. |
| 0.2 | 12/12/2026 | Consolidação dos identificadores, complementação das regras existentes, inclusão das regras RN039 a RN042, rastreabilidade com a especificação anterior, delimitação do protótipo e reorganização das pendências. |

---

**Status:** minuta para revisão e validação.
