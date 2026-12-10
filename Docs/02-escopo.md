# 02 — Escopo do FlowDetail

**Projeto:** FlowDetail
**Documento:** Definição de Escopo
**Versão:** 1.0
**Status:** Em desenvolvimento
**Instituição:** IFRN — Campus Caicó
**Curso:** Técnico em Informática para Internet

## 1. Objetivo do documento

Este documento define os limites funcionais do FlowDetail, apresentando os recursos previstos para o sistema, suas características gerais e as funcionalidades que não fazem parte da primeira versão.

## 2. Escopo do sistema

O FlowDetail será um sistema web destinado ao gerenciamento de pequenas empresas de estética automotiva, com foco inicial em um único estabelecimento e um único usuário proprietário.

A primeira versão deverá contemplar os seguintes módulos:

### 2.1. Autenticação e acesso

- Login obrigatório para acesso ao sistema.
- Utilização inicial por um único usuário proprietário.
- Proteção das funcionalidades internas contra acesso não autenticado.

### 2.2. Clientes e veículos

- Cadastro e consulta de clientes.
- Edição e exclusão de registros.
- Cadastro e gerenciamento de veículos vinculados aos clientes.
- Possibilidade de realizar um cadastro simplificado de cliente durante o agendamento.

### 2.3. Serviços

- Cadastro dos serviços oferecidos pelo estabelecimento.
- Definição de valores e duração dos serviços.
- Consulta, edição e exclusão de serviços.
- Seleção de múltiplos serviços em um mesmo agendamento.

### 2.4. Agendamentos

- Criação, consulta, edição e cancelamento de agendamentos.
- Associação de clientes, veículos e serviços.
- Seleção de um ou mais serviços por agendamento.
- Cálculo da duração total com base nos serviços selecionados.
- Bloqueio de horários conflitantes.
- Armazenamento dos valores e das durações dos serviços como registros históricos do agendamento.

### 2.5. Controle financeiro

- Registro manual de receitas e despesas.
- Geração automática de receita a partir da conclusão de um serviço.
- Criação da receita inicialmente com situação pendente.
- Atualização da mesma receita para recebida após a confirmação do pagamento.
- Registro da data de recebimento.
- Consulta das movimentações financeiras.

### 2.6. Orçamentos

- Elaboração de orçamentos para clientes.
- Seleção de serviços e respectivos valores.
- Geração de orçamento em formato textual.
- Geração de orçamento em PDF.
- Preservação dos valores utilizados no momento da elaboração do orçamento.

### 2.7. Backup

- Possibilidade de realizar backups manualmente.
- Previsão de execução automática de backups.
- Recursos destinados à preservação e recuperação dos dados.

## 3. Regras e limitações gerais

- A primeira versão será destinada a um único usuário proprietário.
- O sistema será inicialmente planejado para execução em ambiente local.
- Cada agendamento deverá possuir pelo menos um serviço.
- A duração total do agendamento será calculada pela soma das durações dos serviços selecionados.
- Horários conflitantes deverão ser bloqueados.
- A conclusão de um serviço deverá gerar uma única receita pendente.
- A confirmação do pagamento deverá atualizar a receita existente, sem gerar um novo lançamento.
- Valores e durações dos serviços deverão ser preservados como snapshots no agendamento.
- Os valores dos serviços deverão ser preservados no orçamento no momento de sua elaboração.

## 4. Fora do escopo da primeira versão

Não estão previstos inicialmente:

- Cadastro e gerenciamento de múltiplos usuários.
- Controle de permissões por níveis de acesso.
- Aplicativo móvel nativo.
- Integração com sistemas externos de pagamento.
- Emissão fiscal ou integração com sistemas de nota fiscal.
- Disponibilização pública do sistema como serviço em nuvem.
- Integração com plataformas externas de agendamento.
- Comercialização e implantação para outros estabelecimentos.

Esses recursos poderão ser avaliados em versões futuras, conforme a evolução do projeto.

## 5. Ambiente previsto

A primeira versão será planejada como uma aplicação web executada em ambiente local, utilizando um computador como ambiente inicial de execução e armazenamento dos dados.

As tecnologias, ferramentas e arquitetura definitiva ainda serão definidas durante a etapa de planejamento técnico.

## 6. Evolução prevista

Após a implementação e validação da primeira versão, poderão ser avaliadas melhorias como:

- Suporte a múltiplos usuários.
- Acesso remoto.
- Hospedagem em servidor externo.
- Personalização para diferentes estabelecimentos.
- Novas funcionalidades de gestão.

A inclusão dessas melhorias dependerá da avaliação das necessidades do projeto e da viabilidade técnica.