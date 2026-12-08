# FlowDetail

**Sistema web para gestão de serviços de estética automotiva.**

## Sobre o projeto

O **FlowDetail** é uma proposta de sistema web desenvolvida com o objetivo de auxiliar na organização e administração de pequenos negócios do segmento de estética automotiva.

A ideia surgiu a partir da experiência prática com a administração de uma estética automotiva de pequeno porte, identificando a necessidade de centralizar informações, organizar agendamentos, controlar movimentações financeiras e facilitar a elaboração de orçamentos.

Inicialmente, o sistema será desenvolvido para atender às necessidades do próprio negócio, considerando sua rotina e seus processos operacionais. Futuramente, existe a possibilidade de adaptar a solução para outras estéticas automotivas e lava-jatos.

> FlowDetail é o nome provisório do projeto e poderá ser ajustado durante seu desenvolvimento.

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
- Utilização dos serviços cadastrados na composição de agendamentos e orçamentos.

### 3. Agendamentos
- Registro e gerenciamento de agendamentos.
- Associação de clientes, veículos e múltiplos serviços.
- Cálculo automático da duração total com base nos serviços selecionados.
- Verificação de disponibilidade e bloqueio de horários conflitantes.

### 4. Controle financeiro
- Registro manual de receitas e despesas.
- Geração automática de receitas relacionadas aos serviços concluídos.
- Identificação de receitas pendentes e recebidas.
- Atualização do lançamento financeiro após a confirmação do pagamento.
- Consulta e acompanhamento das movimentações financeiras.

**Fluxo da receita automática:**

1. O serviço é marcado como concluído.
2. O sistema gera automaticamente uma receita pendente.
3. Após a confirmação do pagamento, o lançamento passa para o status recebido.

### 5. Gerenciamento de orçamentos
- Elaboração de orçamentos com os serviços selecionados.
- Cálculo automático dos valores.
- Geração de orçamentos em formato textual.
- Exportação de documentos em PDF.
- Consulta ao histórico de orçamentos.

### 6. Autenticação e backups
- Acesso ao sistema mediante login.
- Utilização individual pelo proprietário do negócio.
- Geração de backups manuais.
- Realização de backups automáticos.
- Possibilidade de restauração dos dados.

## Funcionamento previsto

A primeira versão do FlowDetail está planejada para funcionar localmente, utilizando um servidor executado na própria máquina do responsável pelo negócio.

Essa abordagem permitirá desenvolver e validar inicialmente o sistema em um ambiente controlado, atendendo às necessidades operacionais da estética.

Possibilidades futuras de hospedagem externa e acesso remoto poderão ser avaliadas conforme a evolução do projeto.

## Tecnologias

As tecnologias utilizadas ainda estão em fase de definição.

A escolha da linguagem de programação, dos frameworks, do banco de dados e das ferramentas complementares será realizada durante o planejamento técnico, considerando os requisitos levantados e as orientações acadêmicas.

## Organização da documentação

A documentação do projeto será mantida no diretório `docs/`, reunindo especificações, regras de negócio, modelagem, planejamento e demais registros necessários ao desenvolvimento.

```text
FlowDetail/
├── README.md
├── docs/
│   ├── 01-visao-geral.md
│   ├── 02-escopo.md
│   ├── 03-especificacao-requisitos.md
│   ├── 04-regras-negocio.md
│   └── ...
└── src/
```

A estrutura será ampliada conforme o avanço do planejamento e da implementação.

## Contexto acadêmico

O projeto está sendo desenvolvido no contexto do curso Técnico em Informática para Internet do IFRN — Campus Caicó.

A proposta poderá ser utilizada como base para atividades acadêmicas, incluindo Projeto Integrador (PI) e outras atividades curriculares, desde que sua aplicação, escopo e documentação sejam devidamente alinhados e validados com os professores e a coordenação responsáveis.

O desenvolvimento também busca aplicar conhecimentos de engenharia de software, levantamento de requisitos, documentação técnica e gerenciamento de versões com Git e GitHub.

## Gerenciamento de versões

O projeto utiliza **Git** para controle de versão e **GitHub** para hospedagem do repositório remoto.

O histórico de desenvolvimento será organizado por meio de commits documentados e utilização de branches, seguindo um fluxo de trabalho definido e registrado na documentação.

## Status do projeto

**Em fase de planejamento e documentação.**

Atualmente, o foco está no levantamento e na especificação dos requisitos, na definição das regras de negócio e na organização da documentação técnica.

A implementação será iniciada após a consolidação e validação das etapas de planejamento.

---

*FlowDetail — Organização e gestão para a estética automotiva.*