# 01 — Visão Geral do FlowDetail

**Projeto:** FlowDetail

**Documento:** Visão Geral

**Versão:** 1.1

**Data de atualização:** 12/12/2026

**Status:** Em desenvolvimento

**Instituição:** IFRN — Campus Caicó

**Curso:** Técnico em Informática para Internet

## 1. Apresentação

O FlowDetail é um sistema web voltado à gestão de pequenas empresas do segmento de estética automotiva, como estéticas automotivas e lava-jatos.

A proposta é centralizar informações e facilitar o controle das atividades administrativas e operacionais do negócio, reunindo funcionalidades de cadastro de clientes e veículos, gerenciamento de serviços, agendamentos, controle financeiro e elaboração de orçamentos.

O desenvolvimento inicial será direcionado à utilização em uma estética automotiva própria, considerando necessidades identificadas na prática.

Futuramente, o sistema poderá ser adaptado para atender outros estabelecimentos do mesmo segmento, conforme sua evolução e validação.

## 2. Problema identificado

A administração de uma estética automotiva envolve diferentes atividades, como:

- Organização de horários e agendamentos.
- Registro de clientes e veículos.
- Gerenciamento dos serviços oferecidos.
- Controle dos serviços realizados.
- Acompanhamento de receitas e despesas.
- Elaboração e consulta de orçamentos.

Quando essas informações são mantidas de maneira dispersa ou por meio de controles manuais, podem surgir dificuldades de organização, acompanhamento financeiro e recuperação de dados.

A ausência de mecanismos integrados também pode favorecer conflitos de horários, inconsistências nos registros e retrabalho em atividades administrativas.

O FlowDetail busca oferecer uma solução centralizada para reduzir essas dificuldades e tornar a gestão do negócio mais organizada.

## 3. Objetivo geral

Desenvolver um sistema web para auxiliar no gerenciamento das atividades administrativas e operacionais de uma estética automotiva, centralizando informações e automatizando processos que contribuam para a organização do negócio.

## 4. Objetivos específicos

- Permitir o cadastro e gerenciamento de clientes e veículos.
- Organizar os serviços oferecidos pelo estabelecimento.
- Gerenciar agendamentos e evitar conflitos de horários.
- Calcular a duração prevista dos agendamentos com base nos serviços selecionados.
- Registrar receitas e despesas.
- Automatizar o registro de receitas a partir da conclusão dos serviços.
- Diferenciar receitas pendentes de receitas efetivamente recebidas.
- Elaborar orçamentos em formato textual e PDF.
- Preservar informações históricas de agendamentos e orçamentos.
- Disponibilizar mecanismos de autenticação e proteção de acesso.
- Oferecer recursos de backup e restauração para preservação dos dados.

## 5. Público-alvo

O público-alvo inicial é o proprietário de uma pequena estética automotiva que necessita organizar os processos administrativos e operacionais do estabelecimento.

A primeira versão será direcionada a um único estabelecimento e a um único usuário administrativo.

Em uma possível expansão, o sistema poderá atender outros proprietários de estéticas automotivas e lava-jatos que apresentem necessidades semelhantes.

## 6. Proposta de solução

O FlowDetail será desenvolvido como uma aplicação web, inicialmente planejada para execução em ambiente local.

A solução deverá reunir, em um único sistema, os principais recursos necessários à gestão do estabelecimento, permitindo que o usuário acompanhe clientes, veículos, serviços, agendamentos, movimentações financeiras e orçamentos.

O sistema será inicialmente destinado a um único usuário, com autenticação obrigatória.

A centralização das informações deverá facilitar a consulta aos registros, reduzir atividades repetitivas e preservar o histórico das operações realizadas.

## 7. Abordagem tecnológica inicial

Para o desenvolvimento do protótipo inicial, foram selecionadas as seguintes tecnologias:

| Tecnologia | Finalidade |
|---|---|
| Python | Implementação da lógica da aplicação. |
| Flask | Desenvolvimento da aplicação web. |
| SQLite | Persistência e gerenciamento dos dados. |
| HTML | Estruturação das interfaces. |
| CSS | Estilização das interfaces. |
| JavaScript | Implementação de interações nas interfaces, quando necessária. |
| Git | Controle de versões. |
| GitHub | Hospedagem do repositório e gerenciamento das alterações. |

A seleção inicial considera a proposta de execução local, a simplicidade de configuração e a possibilidade de desenvolvimento incremental.

As tecnologias e a arquitetura definitiva poderão ser revisadas durante o planejamento técnico e a orientação acadêmica.

## 8. Estratégia de desenvolvimento

O FlowDetail será desenvolvido individualmente, de maneira incremental.

O desenvolvimento deverá considerar as seguintes atividades:

1. Levantamento e análise de requisitos.
2. Definição das regras de negócio.
3. Modelagem dos dados.
4. Definição da arquitetura da aplicação.
5. Implementação das funcionalidades.
6. Realização de testes.
7. Validação do sistema.
8. Manutenção e evolução da documentação.

A implementação será organizada em módulos, permitindo desenvolver, testar e integrar funcionalidades progressivamente.

O gerenciamento de versões será realizado utilizando Git e GitHub, seguindo a estratégia GitHub Flow.

As alterações deverão ser registradas por meio de commits objetivos, branches específicas e Pull Requests.

## 9. Contexto acadêmico

O FlowDetail está sendo desenvolvido no contexto do curso Técnico em Informática para Internet do Instituto Federal de Educação, Ciência e Tecnologia do Rio Grande do Norte (IFRN) — Campus Caicó.

A proposta está relacionada ao desenvolvimento do Projeto Integrador (PI), com possibilidade de aproveitamento em atividades de Prática Profissional (PP), mediante validação com os professores e a coordenação responsáveis.

O projeto também permite a aplicação prática dos conhecimentos de controle de versões abordados na disciplina de Tópicos Específicos I.

O desenvolvimento busca integrar conhecimentos de engenharia de software, documentação técnica, programação, banco de dados, controle de versões e testes de software.

## 10. Resultados esperados

Espera-se que o FlowDetail contribua para:

- Melhor organização das atividades diárias.
- Maior controle dos agendamentos.
- Centralização das informações do negócio.
- Acompanhamento mais eficiente das receitas e despesas.
- Redução de tarefas administrativas repetitivas.
- Maior facilidade na elaboração e consulta de orçamentos.
- Preservação do histórico das operações realizadas.
- Redução de inconsistências nos registros.
- Aplicação prática dos conhecimentos adquiridos durante a formação técnica.

Esses resultados representam expectativas do projeto e deverão ser avaliados após a implementação e validação do sistema.

## 11. Documentos relacionados

- `README.md` — apresentação geral do repositório.
- `Docs/02-escopo.md` — definição dos limites do sistema.
- `Docs/03-especificacao-requisitos.md` — especificação dos requisitos.
- `Docs/04-regras-negocio.md` — definição das regras de negócio.
- `Docs/10-fluxo-git.md` — estratégia de gerenciamento de versões.
- `Docs/11-evidencias-git.md` — registros da utilização do Git e GitHub.

## 12. Considerações finais

O FlowDetail será desenvolvido de forma incremental, considerando as necessidades reais de uma estética automotiva e buscando aplicar conhecimentos adquiridos durante a formação técnica.

As decisões de implementação deverão respeitar os requisitos e as regras de negócio documentados, considerando as validações realizadas ao longo do desenvolvimento.

A documentação deverá acompanhar a evolução do sistema, mantendo a consistência entre o planejamento e as funcionalidades efetivamente implementadas.

## 13. Histórico de versões

| Versão | Data | Descrição |
|---|---|---|
| 1.0 | — | Elaboração inicial da visão geral do projeto. |
| 1.1 | 12/12/2026 | Atualização dos objetivos, abordagem tecnológica, estratégia de desenvolvimento, contexto acadêmico e documentos relacionados. |
