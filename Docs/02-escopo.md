# 02 — Escopo do FlowDetail

**Projeto:** FlowDetail

**Documento:** Definição de Escopo

**Versão:** 1.1

**Data de atualização:** 12/12/2026

**Status:** Em desenvolvimento

**Instituição:** IFRN — Campus Caicó

**Curso:** Técnico em Informática para Internet

## 1. Objetivo do documento

Este documento define os limites funcionais do FlowDetail, apresentando os recursos previstos para o sistema, suas características gerais, restrições e funcionalidades que não fazem parte da primeira versão.

Também estabelece a distinção entre o protótipo inicial e a primeira versão funcional completa do sistema, orientando o desenvolvimento incremental do projeto.

## 2. Escopo do sistema

O FlowDetail será um sistema web destinado ao gerenciamento de pequenas empresas de estética automotiva, com foco inicial em um único estabelecimento e um único usuário proprietário.

A primeira versão funcional completa deverá contemplar os módulos descritos a seguir.

### 2.1. Autenticação e acesso

- Login obrigatório para acesso ao sistema.
- Encerramento da sessão do usuário.
- Utilização inicial por um único usuário proprietário.
- Proteção das funcionalidades internas contra acesso não autenticado.

### 2.2. Clientes e veículos

- Cadastro e consulta de clientes.
- Edição de registros.
- Exclusão ou inativação de registros, conforme política de integridade a ser definida.
- Cadastro e gerenciamento de veículos vinculados aos clientes.
- Consulta dos veículos associados a cada cliente.
- Possibilidade de realizar um cadastro simplificado de cliente durante o agendamento.

### 2.3. Serviços

- Cadastro dos serviços oferecidos pelo estabelecimento.
- Registro da descrição, preço e duração prevista de cada serviço.
- Consulta e edição dos serviços cadastrados.
- Exclusão ou inativação de serviços, respeitando os registros históricos e a política de integridade a ser definida.
- Utilização dos serviços cadastrados na composição de agendamentos e orçamentos.
- Seleção de múltiplos serviços em um mesmo agendamento.

### 2.4. Agendamentos

- Criação, consulta, edição e cancelamento de agendamentos.
- Associação de clientes, veículos e serviços, respeitando as regras de vinculação a serem detalhadas.
- Seleção de um ou mais serviços por agendamento.
- Cálculo da duração total com base nos serviços selecionados.
- Cálculo do valor total previsto.
- Cálculo do horário final previsto.
- Verificação da disponibilidade do período de atendimento.
- Bloqueio de horários conflitantes.
- Atualização da situação dos agendamentos.
- Armazenamento dos valores e das durações dos serviços como registros históricos do agendamento.

### 2.5. Controle financeiro

- Registro manual de receitas e despesas.
- Identificação da natureza e da origem das movimentações financeiras.
- Geração automática de receita a partir da conclusão de um serviço.
- Criação da receita inicialmente com situação pendente.
- Atualização da mesma receita para recebida após a confirmação do pagamento.
- Registro da data de recebimento.
- Prevenção de duplicidade de receitas automáticas.
- Consulta das movimentações financeiras por período.
- Separação entre receitas pendentes e receitas efetivamente recebidas.
- Cálculo do saldo financeiro realizado.

### 2.6. Orçamentos

- Elaboração de orçamentos para clientes.
- Seleção de serviços e respectivos valores.
- Cálculo automático do valor total do orçamento.
- Geração de orçamento em formato textual.
- Exportação de orçamento em PDF.
- Consulta ao histórico de orçamentos.
- Preservação dos valores utilizados no momento da elaboração do orçamento.

### 2.7. Backup e restauração

- Possibilidade de realizar backups manualmente.
- Execução automática de backups conforme periodicidade a ser definida.
- Possibilidade de restauração dos dados.
- Comunicação do resultado das operações de backup e restauração.
- Recursos destinados à preservação e recuperação dos dados.

## 3. Regras e limitações gerais

O desenvolvimento deverá respeitar as seguintes regras e limitações:

- A primeira versão será destinada a um único usuário proprietário.
- O sistema será inicialmente planejado para execução em ambiente local.
- A interface deverá utilizar o português do Brasil.
- Os valores monetários deverão ser apresentados em reais (R$).
- Cada agendamento deverá possuir pelo menos um serviço.
- A duração total do agendamento será calculada pela soma das durações dos serviços selecionados.
- Horários conflitantes entre agendamentos ativos deverão ser bloqueados.
- A conclusão de um serviço deverá gerar uma única receita pendente correspondente.
- A confirmação do pagamento deverá atualizar a receita existente, sem gerar um novo lançamento.
- Receitas pendentes não deverão ser consideradas valores efetivamente recebidos no cálculo do saldo realizado.
- Valores e durações dos serviços deverão ser preservados como registros históricos (snapshots) no agendamento.
- Os valores dos serviços deverão ser preservados no orçamento no momento de sua elaboração.
- Os dados deverão permanecer disponíveis após o encerramento e a reabertura da aplicação.
- As operações de cadastro e alteração deverão realizar a validação dos dados informados.

As regras detalhadas deverão ser consultadas na especificação de requisitos e no documento de regras de negócio.

## 4. Fora do escopo da primeira versão

Não estão previstos inicialmente:

- Cadastro e gerenciamento de múltiplos usuários.
- Controle de permissões por níveis de acesso.
- Gerenciamento simultâneo de múltiplos estabelecimentos.
- Aplicativo móvel nativo.
- Agendamento público realizado diretamente pelos clientes.
- Envio automático de mensagens por WhatsApp.
- Integração com sistemas externos de pagamento.
- Emissão fiscal ou integração com sistemas de nota fiscal.
- Controle de estoque.
- Disponibilização pública do sistema como serviço em nuvem.
- Acesso remoto pela internet.
- Integração com plataformas externas de agendamento.
- Comercialização e implantação para outros estabelecimentos.
- Gerenciamento de assinaturas e planos comerciais.

Esses recursos poderão ser avaliados em versões futuras, conforme a evolução do projeto.

## 5. Ambiente previsto

A primeira versão será planejada como uma aplicação web executada em ambiente local, utilizando um computador como ambiente inicial de execução e armazenamento dos dados.

O acesso à aplicação será realizado por meio de um navegador web.

Para o desenvolvimento do protótipo inicial, foram selecionadas as seguintes tecnologias:

| Tecnologia | Finalidade |
|---|---|
| Python | Desenvolvimento da lógica da aplicação. |
| Flask | Desenvolvimento da aplicação web. |
| SQLite | Armazenamento e gerenciamento dos dados. |
| HTML | Estruturação das interfaces. |
| CSS | Estilização das interfaces. |
| JavaScript | Interatividade das interfaces, quando necessária. |

O gerenciamento de versões será realizado utilizando Git e GitHub, seguindo a estratégia GitHub Flow.

As tecnologias selecionadas representam uma abordagem inicial para o desenvolvimento do protótipo e poderão ser revisadas durante o planejamento técnico e a orientação acadêmica.

## 6. Desenvolvimento incremental

O FlowDetail será desenvolvido de maneira incremental, permitindo a implementação, a verificação e a integração progressiva de suas funcionalidades.

Para fins de planejamento, o desenvolvimento será dividido em um protótipo inicial e uma primeira versão funcional completa.

### 6.1. Protótipo inicial — versão 0.1

O protótipo inicial terá como objetivo estabelecer uma base técnica para o desenvolvimento do sistema e demonstrar a integração entre a aplicação web e o banco de dados.

O escopo previsto para essa etapa contempla:

- Configuração do ambiente de desenvolvimento.
- Criação da estrutura inicial da aplicação.
- Configuração do Flask.
- Configuração do banco de dados SQLite.
- Desenvolvimento de interfaces web básicas.
- Cadastro de serviços.
- Consulta e listagem de serviços cadastrados.
- Edição de serviços.
- Exclusão ou inativação de serviços, conforme política aplicável ao protótipo.
- Validação dos dados informados.
- Persistência dos registros no banco de dados.
- Realização de testes básicos de funcionamento.
- Documentação dos procedimentos de instalação e execução.

O módulo de serviços será utilizado como ponto de partida por possuir requisitos definidos e permitir a demonstração das operações fundamentais de gerenciamento de dados.

O protótipo não representa a implementação completa do FlowDetail e não deverá ser considerado adequado para utilização operacional com dados reais antes da implementação dos mecanismos necessários de segurança e validação.

### 6.2. Primeira versão funcional completa

A primeira versão funcional completa deverá contemplar todos os módulos definidos na seção 2 deste documento, considerando os requisitos e as regras de negócio devidamente validados.

A implementação deverá incluir:

- Autenticação e controle de acesso.
- Gerenciamento de clientes e veículos.
- Gerenciamento de serviços.
- Gerenciamento de agendamentos.
- Controle financeiro.
- Gerenciamento de orçamentos.
- Backup e restauração.
- Testes e validação das funcionalidades.

A conclusão dessa versão dependerá do atendimento aos critérios de aceitação definidos na especificação de requisitos.

### 6.3. Controle das alterações de escopo

Novas funcionalidades ou alterações nos requisitos deverão ser avaliadas antes de sua implementação.

Quando uma alteração for aprovada, deverão ser considerados:

- Impactos nos requisitos funcionais e não funcionais.
- Impactos nas regras de negócio.
- Impactos na modelagem de dados.
- Impactos na arquitetura e no código-fonte.
- Impactos nos testes e critérios de aceitação.
- Necessidade de atualização da documentação.
- Impactos no planejamento do desenvolvimento.

As alterações deverão ser registradas e versionadas utilizando Git e GitHub.

## 7. Pendências de definição

Alguns aspectos do funcionamento do sistema ainda dependem de detalhamento e validação, incluindo:

- Campos obrigatórios dos cadastros.
- Política de exclusão e inativação de registros.
- Horários de funcionamento e intervalos de atendimento.
- Situações e transições dos agendamentos.
- Obrigatoriedade da vinculação de veículos aos agendamentos.
- Tratamento de alterações e cancelamentos.
- Pagamentos parciais e formas de pagamento.
- Categorias e critérios de consulta financeira.
- Validade, numeração e demais características dos orçamentos.
- Periodicidade, armazenamento e retenção dos backups.
- Política de credenciais e recuperação de acesso.

Esses aspectos deverão ser detalhados nos documentos de requisitos e regras de negócio antes da implementação das funcionalidades correspondentes.

A existência dessas pendências não representa a aprovação de comportamentos específicos para o sistema.

## 8. Evolução prevista

Após a implementação e validação da primeira versão funcional completa, poderão ser avaliadas melhorias como:

- Suporte a múltiplos usuários.
- Controle de permissões.
- Acesso remoto.
- Hospedagem em servidor externo.
- Personalização para diferentes estabelecimentos.
- Integrações com serviços externos.
- Novas funcionalidades de gestão.
- Possibilidade de comercialização da solução.

A inclusão dessas melhorias dependerá da avaliação das necessidades do projeto e da viabilidade técnica.

## 9. Documentos relacionados

- `README.md` — apresentação geral do projeto.
- `Docs/01-visao-geral.md` — visão geral e objetivos do sistema.
- `Docs/03-especificacao-requisitos.md` — requisitos funcionais e não funcionais.
- `Docs/04-regras-negocio.md` — regras e restrições do sistema.
- `Docs/10-fluxo-git.md` — estratégia de gerenciamento de versões.
- `Docs/11-evidencias-git.md` — registros da utilização do Git e GitHub.

## 10. Considerações finais

O escopo do FlowDetail deverá orientar o planejamento, a implementação e a validação das funcionalidades do sistema.

O desenvolvimento incremental permitirá estabelecer uma base técnica inicial e ampliar progressivamente os recursos disponíveis, respeitando os requisitos e as regras de negócio documentados.

As funcionalidades previstas não deverão ser consideradas implementadas até que seu desenvolvimento e sua verificação tenham sido realizados.

O escopo poderá ser revisado conforme a evolução do projeto e as orientações acadêmicas recebidas.

## 11. Histórico de versões

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | — | Elaboração inicial da definição de escopo. |
| 1.1 | 12/12/2026 | Consolidação do escopo funcional, atualização das tecnologias iniciais, definição do protótipo e organização do desenvolvimento incremental. |
