# FlowDetail

**Sistema web para gestão de serviços de estética automotiva.**

## Sobre o projeto

O **FlowDetail** é um sistema web desenvolvido com o objetivo de auxiliar na organização e administração de pequenos negócios do segmento de estética automotiva.

A ideia surgiu a partir da experiência prática com a administração de uma estética automotiva de pequeno porte, identificando a necessidade de centralizar informações, organizar agendamentos, controlar movimentações financeiras e facilitar a elaboração de orçamentos.

Inicialmente, o sistema será desenvolvido para atender às necessidades do próprio negócio, considerando sua rotina e seus processos operacionais. Futuramente, existe a possibilidade de adaptar a solução para outras estéticas automotivas e lava-jatos.

## Objetivos

- Centralizar as informações administrativas da estética automotiva.
- Organizar clientes, veículos, serviços e agendamentos.
- Facilitar o controle de receitas e despesas.
- Automatizar processos financeiros relacionados à execução dos serviços.
- Simplificar a elaboração e emissão de orçamentos.
- Oferecer uma solução prática e adequada à realidade de pequenos negócios do setor.

## Funcionalidades planejadas

### 1. Gerenciamento de clientes e veículos

- Cadastro e gerenciamento de clientes.
- Cadastro de veículos vinculados aos respectivos clientes.
- Possibilidade de cadastrar rapidamente um cliente durante a criação de um agendamento.

### 2. Gerenciamento de serviços

- Cadastro dos serviços oferecidos pela estética.
- Definição de preços e duração estimada dos serviços.
- Consulta, edição e gerenciamento dos serviços cadastrados.
- Utilização dos serviços cadastrados na composição de agendamentos e orçamentos.

### 3. Agendamentos

- Registro e gerenciamento de agendamentos.
- Associação de clientes, veículos e múltiplos serviços.
- Cálculo automático da duração total com base nos serviços selecionados.
- Verificação de disponibilidade e bloqueio de horários conflitantes.
- Preservação dos valores e das durações dos serviços registrados no agendamento.

### 4. Controle financeiro

- Registro manual de receitas e despesas.
- Geração automática de receitas relacionadas aos serviços concluídos.
- Identificação de receitas pendentes e recebidas.
- Atualização do lançamento financeiro após a confirmação do pagamento.
- Consulta e acompanhamento das movimentações financeiras.
- Separação entre receitas pendentes e valores efetivamente recebidos.

**Fluxo da receita automática:**

1. O serviço é marcado como concluído.
2. O sistema gera automaticamente uma receita pendente.
3. Após a confirmação do pagamento, o lançamento passa para o status recebido.

A confirmação do pagamento deverá atualizar o lançamento existente, evitando a duplicação de receitas.

### 5. Gerenciamento de orçamentos

- Elaboração de orçamentos com os serviços selecionados.
- Cálculo automático dos valores.
- Geração de orçamentos em formato textual.
- Exportação de documentos em PDF.
- Consulta ao histórico de orçamentos.
- Preservação dos valores registrados no momento da emissão.

### 6. Autenticação e backups

- Acesso ao sistema mediante login.
- Utilização individual pelo proprietário do negócio.
- Geração de backups manuais.
- Realização de backups automáticos.
- Possibilidade de restauração dos dados.

## Funcionamento previsto

A primeira versão do FlowDetail está planejada para funcionar localmente, utilizando um servidor executado na própria máquina do responsável pelo negócio.

Essa abordagem permitirá desenvolver e validar inicialmente o sistema em um ambiente controlado, atendendo às necessidades operacionais da estética.

Possibilidades futuras de hospedagem externa, acesso remoto e utilização por outros estabelecimentos poderão ser avaliadas conforme a evolução do projeto.

## Tecnologias

Para o desenvolvimento do protótipo inicial, foram selecionadas as seguintes tecnologias e ferramentas:

| Tecnologia | Finalidade |
|---|---|
| Python | Desenvolvimento da lógica da aplicação. |
| Flask | Framework para desenvolvimento da aplicação web. |
| SQLite | Armazenamento e gerenciamento dos dados. |
| HTML | Estruturação das interfaces. |
| CSS | Estilização das interfaces. |
| JavaScript | Interatividade das interfaces, quando necessária. |
| Git | Controle de versões. |
| GitHub | Hospedagem do repositório e gerenciamento das alterações. |

A seleção considera a proposta de execução local, a simplicidade de configuração e as necessidades iniciais do sistema.

As tecnologias poderão ser revisadas durante o planejamento técnico e a orientação acadêmica.

## Organização do repositório

A documentação do projeto é mantida no diretório `Docs/`, reunindo especificações, regras de negócio, planejamento e registros relacionados ao desenvolvimento.

### Estrutura documental atual

```text
FlowDetail/
├── README.md
└── Docs/
    ├── 01-visao-geral.md
    ├── 02-escopo.md
    ├── 03-especificacao-requisitos.md
    ├── 04-regras-negocio.md
    ├── 10-fluxo-git.md
    └── 11-evidencias-git.md
```

### Documentação

| Documento | Descrição |
|---|---|
| [01 — Visão Geral](Docs/01-visao-geral.md) | Apresentação, objetivos e proposta do sistema. |
| [02 — Escopo](Docs/02-escopo.md) | Definição dos limites e funcionalidades previstas. |
| [03 — Especificação de Requisitos](Docs/03-especificacao-requisitos.md) | Requisitos funcionais, não funcionais e critérios de aceitação. |
| [04 — Regras de Negócio](Docs/04-regras-negocio.md) | Regras e restrições que orientam o funcionamento do sistema. |
| [10 — Fluxo Git](Docs/10-fluxo-git.md) | Estratégia de gerenciamento de versões adotada. |
| [11 — Evidências Git](Docs/11-evidencias-git.md) | Registros da utilização do Git e GitHub. |

A estrutura do repositório será ampliada conforme o avanço da documentação e da implementação do código-fonte.

## Contexto acadêmico

O projeto está sendo desenvolvido individualmente no contexto do curso Técnico em Informática para Internet do Instituto Federal de Educação, Ciência e Tecnologia do Rio Grande do Norte (IFRN) — Campus Caicó.

A proposta está relacionada ao desenvolvimento do Projeto Integrador (PI), com possibilidade de aproveitamento em atividades de Prática Profissional (PP), mediante alinhamento e validação com os professores e a coordenação responsáveis.

O projeto também é utilizado para aplicação prática dos conhecimentos de controle de versões com Git e GitHub, abordados na disciplina de Tópicos Específicos I.

O desenvolvimento busca aplicar conhecimentos de:

- Engenharia de software.
- Levantamento e análise de requisitos.
- Documentação técnica.
- Modelagem de dados.
- Desenvolvimento web.
- Banco de dados.
- Controle de versões.
- Testes de software.

## Gerenciamento de versões

O projeto utiliza Git para controle de versões e GitHub para hospedagem do repositório remoto.

A estratégia de gerenciamento de versões adotada é o **GitHub Flow**, utilizando:

- Branch principal `main`.
- Branches específicas para cada alteração.
- Commits claros e objetivos.
- Pull Requests.
- Revisão das alterações antes da integração.
- Merge das alterações na branch principal.

As branches são organizadas utilizando os seguintes prefixos:

| Prefixo | Finalidade |
|---|---|
| `docs/` | Alterações na documentação. |
| `feat/` | Implementação de funcionalidades. |
| `fix/` | Correção de problemas. |
| `refactor/` | Reorganização do código sem alteração de comportamento. |

Mais informações estão disponíveis no documento [Fluxo de Trabalho com Git e GitHub](Docs/10-fluxo-git.md).

## Status do projeto

**Em desenvolvimento — fase de planejamento e preparação da implementação inicial.**

### Planejamento e documentação

- [x] Definição da proposta do sistema.
- [x] Definição dos objetivos.
- [x] Elaboração da visão geral.
- [x] Definição do escopo inicial.
- [x] Levantamento inicial de requisitos.
- [x] Levantamento inicial das regras de negócio.
- [x] Definição do fluxo de gerenciamento de versões.
- [x] Seleção das tecnologias para o protótipo.
- [ ] Consolidação e validação dos requisitos.
- [ ] Consolidação e validação das regras de negócio.
- [ ] Modelagem de dados.
- [ ] Definição da arquitetura do sistema.

### Implementação

- [ ] Configuração do ambiente de desenvolvimento.
- [ ] Desenvolvimento da estrutura inicial da aplicação.
- [ ] Implementação do gerenciamento de serviços.
- [ ] Implementação da autenticação.
- [ ] Implementação do gerenciamento de clientes e veículos.
- [ ] Implementação dos agendamentos.
- [ ] Implementação do controle financeiro.
- [ ] Implementação dos orçamentos.
- [ ] Implementação dos mecanismos de backup.
- [ ] Testes e validação do sistema.

O desenvolvimento será realizado de forma incremental, respeitando os requisitos documentados e as decisões validadas ao longo do projeto.

---

*FlowDetail — Organização e gestão para a estética automotiva.*
