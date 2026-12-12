
# Especificação de Requisitos de Software (ERS) — FlowDetail

| Campo | Informação |
|---|---|
| Projeto | FlowDetail |
| Documento | DF-ERS-001 |
| Versão | 0.4 |
| Data de atualização | 12/12/2026 |
| Situação | Minuta para validação |
| Instituição | IFRN — Campus Caicó |
| Curso | Técnico em Informática para Internet |

## Histórico de versões

| Versão | Descrição |
|---|---|
| 0.1 | Levantamento inicial do objetivo, escopo e funcionalidades. |
| 0.2 | Decisões sobre usuário único, conflitos de agenda, múltiplos serviços, financeiro e orçamentos. |
| 0.3 | Autenticação, duração calculada pelos serviços, cadastro rápido de clientes, backup manual e automático e ciclo de receitas pendentes e recebidas. |
| 0.4 | Atualização tecnológica, consolidação das referências às regras de negócio, delimitação do protótipo inicial, critérios de aceitação e reorganização das pendências. |

## 1. Introdução

### 1.1. Objetivo do documento

Este documento apresenta a Especificação de Requisitos de Software do FlowDetail, estabelecendo os requisitos funcionais e não funcionais necessários ao desenvolvimento do sistema.

A especificação deverá servir como referência para:

- Levantamento e análise de requisitos.
- Modelagem de dados.
- Definição da arquitetura.
- Planejamento do desenvolvimento.
- Implementação das funcionalidades.
- Elaboração de casos de uso.
- Planejamento e execução de testes.
- Validação do sistema.
- Manutenção e evolução do projeto.

Os requisitos representam o entendimento atual das necessidades do negócio e deverão ser revisados conforme o levantamento e a orientação acadêmica evoluírem.

### 1.2. Objetivo do sistema

O FlowDetail pretende apoiar o gerenciamento de uma pequena empresa de estética automotiva, centralizando informações relacionadas aos clientes, veículos, serviços, agendamentos, orçamentos e movimentações financeiras.

A primeira versão funcional completa será destinada ao proprietário do estabelecimento, com execução inicialmente prevista em ambiente local.

A possibilidade de adaptação ou disponibilização futura do sistema para outras estéticas automotivas e lava-jatos constitui uma perspectiva de evolução, não uma obrigação da primeira versão.

### 1.3. Convenções

| Identificador | Significado |
|---|---|
| RF | Requisito funcional. |
| RNF | Requisito não funcional. |
| RN | Regra de negócio. |
| P | Pendência da especificação de requisitos. |
| PN | Pendência de negócio registrada no documento DOC-DF-04. |
| CA | Critério de aceitação. |
| CV-RN | Critério de validação de regra de negócio. |

A expressão "O sistema deverá" representa uma necessidade especificada, sujeita ao processo de validação.

Os identificadores deverão permanecer estáveis sempre que possível, permitindo a rastreabilidade entre documentos, implementação e testes.

### 1.4. Documentos relacionados

- `README.md` — apresentação geral do projeto.
- `Docs/01-visao-geral.md` — visão geral e objetivos.
- `Docs/02-escopo.md` — delimitação do escopo.
- `Docs/04-regras-negocio.md` — referência central das regras de negócio.
- `Docs/10-fluxo-git.md` — estratégia de versionamento.
- `Docs/11-evidencias-git.md` — evidências do processo de versionamento.

## 2. Visão geral do sistema

### 2.1. Perfil do usuário

A primeira versão funcional completa atenderá um único usuário administrativo: o proprietário do estabelecimento.

O proprietário será responsável pela utilização e manutenção das informações administrativas do sistema.

Não estão previstos, nesta versão, múltiplos funcionários, perfis de acesso ou diferentes níveis de permissão.

O acesso às funcionalidades administrativas deverá ser protegido por autenticação.

### 2.2. Ambiente de execução

O sistema será desenvolvido como uma aplicação web, inicialmente destinada à execução local no computador do proprietário.

A interface deverá utilizar o português do Brasil e apresentar valores monetários em reais.

A execução local não implica disponibilização pública da aplicação na internet.

### 2.3. Tecnologias selecionadas para o protótipo

| Tecnologia | Finalidade |
|---|---|
| Python | Desenvolvimento da lógica da aplicação. |
| Flask | Framework para desenvolvimento da aplicação web. |
| SQLite | Armazenamento e persistência dos dados. |
| HTML | Estruturação das interfaces. |
| CSS | Apresentação visual das interfaces. |
| JavaScript | Interatividade, quando necessária. |
| Git | Controle de versões. |
| GitHub | Hospedagem do repositório e gerenciamento das alterações. |

As tecnologias foram selecionadas para a construção do protótipo inicial.

A arquitetura definitiva poderá ser revisada conforme as necessidades técnicas do sistema e as orientações acadêmicas recebidas.

### 2.4. Escopo funcional completo

O sistema deverá contemplar:

1. Autenticação do proprietário.
2. Gerenciamento de clientes e veículos.
3. Gerenciamento de serviços.
4. Criação e gerenciamento de agendamentos.
5. Associação de múltiplos serviços aos agendamentos.
6. Verificação de disponibilidade e prevenção de conflitos.
7. Geração de orçamentos em texto e PDF.
8. Registro manual de receitas e despesas.
9. Geração automática de receitas pendentes.
10. Confirmação de recebimentos.
11. Consultas e acompanhamento financeiro.
12. Backup manual, automático e restauração dos dados.

### 2.5. Fora do escopo inicial

Não fazem parte do escopo inicialmente previsto:

- Agendamento público realizado diretamente pelo cliente.
- Envio automático de mensagens pelo WhatsApp.
- Integração com meios de pagamento.
- Controle de estoque.
- Aplicativo móvel nativo.
- Hospedagem em nuvem.
- Acesso remoto.
- Planos comerciais e assinaturas.
- Gerenciamento de múltiplas empresas.
- Múltiplos usuários administrativos e níveis de acesso.

Esses aspectos poderão ser avaliados futuramente, mediante revisão formal do escopo.

## 3. Requisitos funcionais

Os requisitos funcionais descrevem as operações e os comportamentos que deverão ser disponibilizados pelo sistema.

As referências da coluna RN correspondem aos identificadores consolidados no documento `04-regras-negocio.md`, versão 0.2.

O símbolo "—" indica que não existe uma regra de negócio específica diretamente associada ao requisito nesta versão.

### 3.1. Autenticação e acesso

| ID | Requisito funcional | RN relacionadas |
|---|---|---|
| RF001 | O sistema deverá permitir que o proprietário acesse as funcionalidades administrativas por autenticação. | RN001, RN002 |
| RF002 | O sistema deverá permitir que o proprietário encerre sua sessão. | RN002, RN003 |
| RF003 | O sistema deverá restringir o acesso aos dados e às funcionalidades administrativas a sessões autenticadas. | RN002, RN003 |

### 3.2. Clientes e veículos

| ID | Requisito funcional | RN relacionadas |
|---|---|---|
| RF004 | O sistema deverá permitir cadastrar clientes. | — |
| RF005 | O sistema deverá permitir consultar e editar clientes, além de excluí-los ou inativá-los conforme a política de integridade a definir. | RN004, RN005, RN006 |
| RF006 | O sistema deverá permitir cadastrar veículos vinculados a clientes. | RN004, RN005 |
| RF007 | O sistema deverá permitir consultar e editar veículos, além de excluí-los ou inativá-los respeitando os vínculos existentes. | RN004, RN005 |
| RF008 | O sistema deverá permitir localizar clientes e consultar seus veículos associados. | RN004, RN005 |
| RF009 | Durante a criação de um agendamento, o sistema deverá permitir cadastrar rapidamente um cliente ainda não cadastrado, sem abandonar o fluxo. | RN006, RN007, RN008 |

Os campos obrigatórios e as políticas de exclusão ou inativação permanecem pendentes de definição.

### 3.3. Serviços

| ID | Requisito funcional | RN relacionadas |
|---|---|---|
| RF010 | O sistema deverá permitir cadastrar serviços oferecidos pelo estabelecimento. | RN016, RN042 |
| RF011 | O sistema deverá permitir consultar e editar serviços, além de excluí-los ou inativá-los respeitando os registros históricos. | RN017, RN022 |
| RF012 | O cadastro de cada serviço deverá armazenar, no mínimo, descrição, preço e duração prevista. | RN016, RN042 |

### 3.4. Agendamentos

| ID | Requisito funcional | RN relacionadas |
|---|---|---|
| RF013 | O sistema deverá permitir criar agendamentos vinculados a um cliente cadastrado, com data e período de atendimento definidos. | RN006, RN039 |
| RF014 | O sistema deverá permitir selecionar um ou mais serviços por agendamento. | RN009, RN010 |
| RF015 | O sistema deverá calcular a duração total prevista do agendamento pela soma das durações dos serviços selecionados, conforme as regras de duração aplicáveis. | RN011, RN012, RN016 |
| RF016 | O sistema deverá calcular o valor total previsto a partir dos serviços selecionados e das quantidades, quando aplicável. | RN017, RN042 |
| RF017 | O sistema deverá verificar a disponibilidade do período antes de confirmar o agendamento. | RN013, RN015 |
| RF018 | O sistema deverá impedir a confirmação de agendamentos com sobreposição de horário com outro agendamento ativo. | RN014, RN015 |
| RF019 | O sistema deverá permitir consultar agendamentos por data ou período. | RN039 |
| RF020 | O sistema deverá permitir alterar e cancelar agendamentos, conforme as regras de alteração e cancelamento a definir. | RN013, RN014, RN015, RN017 |
| RF021 | O sistema deverá permitir atualizar a situação de um agendamento, incluindo sua conclusão, conforme os estados e as transições a definir. | RN026, RN027 |
| RF022 | O sistema deverá preservar, nos itens do agendamento, os preços e as durações considerados no momento da criação. | RN017 |

A relação entre a conclusão individual de serviços, a conclusão do agendamento e a geração automática de receitas deverá ser detalhada antes da implementação das funcionalidades afetadas.

Essa definição deverá respeitar as regras RN026, RN027, RN030 e RN031.

A obrigatoriedade de vincular um veículo específico ao agendamento também permanece pendente de validação.

### 3.5. Orçamentos

| ID | Requisito funcional | RN relacionadas |
|---|---|---|
| RF023 | O sistema deverá permitir criar um orçamento para um cliente. | — |
| RF024 | O sistema deverá permitir incluir um ou mais serviços em um orçamento. | RN018 |
| RF025 | O sistema deverá calcular e apresentar o valor total do orçamento. | RN019, RN042 |
| RF026 | O sistema deverá gerar uma versão textual do orçamento para consulta e compartilhamento pelo usuário. | RN020 |
| RF027 | O sistema deverá permitir exportar o orçamento em PDF. | RN021 |
| RF028 | O sistema deverá permitir consultar orçamentos anteriores. | RN023 |
| RF029 | O sistema deverá preservar os preços registrados no orçamento no momento de sua emissão. | RN022 |

Os descontos, a validade, a numeração, os estados e a eventual conversão dos orçamentos em agendamentos permanecem pendentes de definição.

### 3.6. Controle financeiro

| ID | Requisito funcional | RN relacionadas |
|---|---|---|
| RF030 | O sistema deverá permitir registrar receitas manualmente. | RN024, RN025, RN040, RN042 |
| RF031 | O sistema deverá permitir registrar despesas manualmente. | RN024, RN025, RN034, RN041, RN042 |
| RF032 | O sistema deverá permitir consultar movimentações financeiras por período. | RN033 |
| RF033 | O sistema deverá identificar a natureza da movimentação financeira como receita ou despesa. | RN040, RN041 |
| RF034 | O sistema deverá identificar a origem da movimentação financeira como manual ou automática. | RN025 |
| RF035 | Ao marcar um serviço como concluído, o sistema deverá gerar automaticamente uma receita pendente vinculada ao serviço ou evento correspondente. | RN026, RN027, RN030, RN031 |
| RF036 | O sistema deverá permitir confirmar o recebimento de uma receita pendente. | RN028 |
| RF037 | Após a confirmação do pagamento, o sistema deverá atualizar o lançamento existente para recebido e registrar a data da confirmação. | RN028, RN029 |
| RF038 | O sistema deverá impedir a geração duplicada de receitas automáticas para o mesmo evento de conclusão. | RN030, RN031 |
| RF039 | O sistema deverá apresentar separadamente os valores pendentes e os valores efetivamente recebidos. | RN032 |
| RF040 | O sistema deverá calcular o saldo realizado de um período considerando as receitas recebidas menos as despesas registradas, sem incluir receitas pendentes como valores recebidos. | RN033 |

O fluxo de geração automática de receitas deverá respeitar a seguinte sequência:

1. Conclusão do serviço.
2. Geração automática da receita pendente.
3. Confirmação do pagamento pelo proprietário.
4. Atualização do lançamento existente para recebido.
5. Registro da data de confirmação do pagamento.

A conclusão de um serviço não deverá ser interpretada como confirmação automática de pagamento.

Os pagamentos parciais, as formas de pagamento, os estornos e os critérios de seleção de datas dos relatórios financeiros permanecem pendentes de definição.

### 3.7. Backup e restauração

| ID | Requisito funcional | RN relacionadas |
|---|---|---|
| RF041 | O sistema deverá permitir iniciar manualmente a criação de um backup. | RN035 |
| RF042 | O sistema deverá realizar backups automáticos conforme periodicidade a definir. | RN036 |
| RF043 | O sistema deverá permitir restaurar os dados a partir de um backup válido, apresentando aviso antes de operações que possam sobrescrever informações atuais. | RN037, RN038 |
| RF044 | O sistema deverá informar o resultado das operações de backup e restauração. | RN035, RN036, RN037, RN038 |

A periodicidade, o armazenamento, a retenção, a proteção dos arquivos e os procedimentos de tratamento de falhas deverão ser definidos antes da implementação completa deste módulo.

## 4. Requisitos não funcionais

Os requisitos não funcionais descrevem características de qualidade, restrições técnicas e condições necessárias ao funcionamento do sistema.

| ID | Requisito não funcional | Critério preliminar de verificação |
|---|---|---|
| RNF001 | A primeira versão deverá funcionar em ambiente local. | Executar a aplicação no ambiente local definido para o projeto. |
| RNF002 | A interface deverá apresentar textos e mensagens em português do Brasil. | Inspecionar os textos e mensagens das interfaces implementadas. |
| RNF003 | Os valores monetários deverão ser apresentados em reais, utilizando a formatação brasileira. | Verificar a apresentação dos valores monetários nas interfaces. |
| RNF004 | Os dados cadastrados deverão permanecer disponíveis após o encerramento e a reabertura da aplicação. | Cadastrar dados, encerrar a aplicação, reiniciá-la e consultar os registros. |
| RNF005 | O sistema deverá validar os dados informados antes de concluir operações de cadastro ou alteração. | Submeter dados válidos e inválidos e verificar o comportamento da aplicação. |
| RNF006 | O sistema deverá apresentar mensagens que permitam compreender erros e problemas ocorridos. | Simular erros de entrada e verificar as mensagens apresentadas. |
| RNF007 | A implementação deverá ser organizada de forma modular, facilitando manutenção e evolução. | Inspecionar a estrutura do código e a separação de responsabilidades. |
| RNF008 | O acesso aos dados administrativos da versão funcional completa deverá ser protegido por autenticação. | Tentar acessar funcionalidades protegidas sem uma sessão autenticada. |
| RNF009 | O sistema deverá oferecer mecanismos de backup e restauração para reduzir o risco de perda de dados. | Criar um backup e verificar a recuperação dos dados em ambiente controlado. |
| RNF010 | A interface deverá adaptar sua apresentação a diferentes tamanhos de tela compatíveis com a aplicação web. | Verificar as interfaces nas dimensões e nos dispositivos definidos para validação. |

Os critérios apresentados são preliminares e deverão ser refinados no plano de testes.

Os ambientes, navegadores e dispositivos prioritários ainda deverão ser definidos.

A autenticação e os mecanismos de backup poderão ser implementados após o protótipo inicial, que deverá permanecer restrito a demonstrações e testes com dados fictícios.

## 5. Regras de negócio

As regras de negócio do FlowDetail estão centralizadas no seguinte documento:

`Docs/04-regras-negocio.md`

Identificador: DOC-DF-04.

Versão de referência: 0.2.

A versão 0.2 do documento contém 42 regras de negócio, identificadas de RN001 a RN042.

### 5.1. Organização das regras

| Grupo | Identificadores |
|---|---|
| Usuário e acesso | RN001 a RN003 |
| Clientes e veículos | RN004 a RN008 |
| Serviços e agendamentos | RN009 a RN017 e RN039 |
| Orçamentos | RN018 a RN023 |
| Controle financeiro | RN024 a RN034, RN040 e RN041 |
| Backup e restauração | RN035 a RN038 |
| Validação de valores monetários | RN042 |

### 5.2. Centralização dos identificadores

A partir desta versão da ERS, os identificadores das regras de negócio deverão corresponder exclusivamente aos identificadores definidos no documento DOC-DF-04.

As regras anteriormente apresentadas nesta especificação foram consolidadas no documento de regras de negócio.

A correspondência entre os identificadores da versão 0.3 da ERS e os identificadores consolidados encontra-se registrada na seção de rastreabilidade do documento DOC-DF-04.

Essa organização tem como finalidade evitar duplicidade de definições e inconsistências entre documentos.

### 5.3. Relação com os requisitos não funcionais

| Requisito | Regras diretamente relacionadas |
|---|---|
| RNF005 | RN004, RN009, RN014, RN016, RN018, RN039, RN042 |
| RNF008 | RN001, RN002, RN003 |
| RNF009 | RN035, RN036, RN037, RN038 |

A tabela apresenta relações diretas identificadas nesta versão e não constitui uma relação exaustiva de todas as dependências.

## 6. Dados principais previstos

A tabela apresenta uma visão conceitual inicial das entidades necessárias ao sistema.

| Entidade | Responsabilidade |
|---|---|
| User | Armazenar os dados necessários à autenticação do proprietário. |
| Client | Armazenar os dados dos clientes. |
| Vehicle | Armazenar os dados dos veículos e seus vínculos com clientes. |
| Service | Armazenar os serviços oferecidos, incluindo descrição, preço e duração prevista. |
| Appointment | Armazenar os dados gerais do agendamento, incluindo cliente, data, horário e situação. |
| AppointmentItem | Representar os serviços selecionados em um agendamento, preservando os valores e as durações considerados e as quantidades, quando aplicáveis. |
| Quote | Armazenar os dados gerais e de emissão dos orçamentos. |
| QuoteItem | Representar os serviços ou itens e valores que compõem um orçamento. |
| FinancialTransaction | Armazenar receitas e despesas, incluindo natureza, situação, origem e referência ao evento relacionado, quando aplicável. |
| Backup | Representar as informações de controle dos backups realizados, incluindo data, tipo e resultado. |

A relação apresentada não constitui uma modelagem definitiva do banco de dados.

Os atributos, tipos de dados, cardinalidades, chaves e restrições de integridade deverão ser definidos em documento específico de modelagem.

A entidade Backup representa uma necessidade conceitual de controle, não necessariamente uma tabela obrigatória do banco de dados.

## 7. Restrições e premissas

1. A primeira versão funcional completa atenderá um único negócio e um único usuário administrativo.
2. O ambiente inicial de execução será local.
3. A aplicação será web, sem obrigatoriedade de hospedagem pública na primeira versão.
4. A duração dos agendamentos será calculada a partir das durações dos serviços selecionados.
5. Os agendamentos poderão conter múltiplos serviços.
6. Os preços e as durações registrados nos agendamentos deverão ser preservados historicamente.
7. Os preços registrados nos orçamentos deverão ser preservados historicamente.
8. O fluxo financeiro deverá distinguir serviços concluídos, receitas pendentes e receitas recebidas.
9. As tecnologias selecionadas para o protótipo são Python, Flask e SQLite, complementadas pelas tecnologias de interface previstas.
10. A arquitetura definitiva permanece sujeita à revisão técnica.
11. O nome FlowDetail constitui a denominação oficial do sistema.
12. O protótipo inicial deverá ser utilizado exclusivamente para demonstração e testes com dados fictícios.
13. A documentação permanece sujeita à validação do proprietário e à orientação acadêmica.

## 8. Delimitação do protótipo v0.1

### 8.1. Objetivo

O protótipo inicial deverá demonstrar a viabilidade técnica da integração entre uma aplicação web desenvolvida com Python e Flask e um banco de dados SQLite.

O módulo selecionado para essa demonstração é o gerenciamento de serviços.

O protótipo não representa a primeira versão funcional completa do FlowDetail.

### 8.2. Requisitos funcionais aplicáveis

| ID | Funcionalidade prevista |
|---|---|
| RF010 | Cadastro de serviços. |
| RF011 | Consulta, edição e exclusão ou inativação de serviços, conforme a política provisória definida para o protótipo. |
| RF012 | Armazenamento da descrição, do preço e da duração prevista. |

A preservação de vínculos históricos prevista no RF011 será verificada integralmente quando os módulos dependentes do cadastro de serviços forem implementados.

### 8.3. Requisitos não funcionais aplicáveis

| ID | Aplicabilidade |
|---|---|
| RNF001 | Execução local. |
| RNF002 | Interface em português do Brasil. |
| RNF003 | Apresentação de valores em reais. |
| RNF004 | Persistência dos registros. |
| RNF005 | Validação dos dados informados. |
| RNF006 | Apresentação de mensagens de erro. |
| RNF007 | Organização modular do código. |
| RNF010 | Adaptação básica das interfaces. |

A verificação integral do RNF010 dependerá da definição dos ambientes prioritários.

### 8.4. Regras de negócio aplicáveis

| ID | Aplicabilidade |
|---|---|
| RN016 | Registro da duração prevista dos serviços. |
| RN042 | Proibição de valores monetários negativos. |

A RN017 e a RN022 deverão ser consideradas na evolução do cadastro de serviços, quando os módulos de agendamentos e orçamentos forem implementados.

### 8.5. Funcionalidades não previstas no protótipo

- Autenticação e gerenciamento de sessões.
- Cadastro de clientes e veículos.
- Gerenciamento de agendamentos.
- Geração de orçamentos.
- Controle financeiro.
- Geração automática de receitas.
- Backup e restauração.

Essas funcionalidades permanecem no escopo da versão funcional completa.

Sua ausência no protótipo não representa a exclusão dos requisitos correspondentes.

### 8.6. Limitações de utilização

O protótipo deverá ser executado em ambiente controlado, utilizando exclusivamente dados fictícios.

Não deverá ser considerado adequado para utilização operacional com informações reais de clientes ou do estabelecimento antes da implementação dos mecanismos necessários de segurança e validação.

## 9. Critérios de aceitação

Os critérios de aceitação estabelecem condições verificáveis para avaliar se as funcionalidades implementadas atendem aos requisitos especificados.

Os critérios deverão ser detalhados posteriormente em casos de teste.

### 9.1. Critérios de aceitação do protótipo

| ID | Cenário | Resultado esperado | Requisitos |
|---|---|---|---|
| CA001 | Cadastrar um serviço com dados válidos. | O serviço é armazenado e disponibilizado para consulta. | RF010, RF012 |
| CA002 | Consultar os serviços cadastrados. | Os registros existentes são apresentados corretamente. | RF011 |
| CA003 | Editar um serviço existente. | As alterações válidas são armazenadas e apresentadas. | RF011 |
| CA004 | Solicitar a exclusão ou inativação de um serviço fictício. | A operação respeita a política definida para o protótipo. | RF011 |
| CA005 | Informar um preço negativo. | A operação é impedida e uma mensagem compreensível é apresentada. | RF012, RNF005, RNF006 |
| CA006 | Tentar cadastrar um serviço sem os dados obrigatórios. | A operação é impedida e os campos necessários são identificados. | RF012, RNF005, RNF006 |
| CA007 | Encerrar e reiniciar a aplicação. | Os serviços anteriormente cadastrados permanecem disponíveis. | RNF004 |
| CA008 | Consultar a interface de serviços. | Os textos são apresentados em português e os preços em reais. | RNF002, RNF003 |
| CA009 | Executar a aplicação no ambiente local. | A aplicação é iniciada e permite acessar o módulo de serviços. | RNF001 |
| CA010 | Inspecionar a estrutura do código-fonte. | A organização apresenta separação de responsabilidades compatível com o protótipo. | RNF007 |
| CA011 | Acessar a interface em diferentes dimensões de tela. | As funcionalidades permanecem utilizáveis nas dimensões selecionadas para teste. | RNF010 |

A política provisória de exclusão ou inativação deverá ser registrada antes da implementação do respectivo comportamento.

### 9.2. Critérios de aceitação da versão funcional completa

| ID | Cenário | Resultado esperado | Requisitos |
|---|---|---|---|
| CA012 | Autenticar o proprietário. | O acesso administrativo é disponibilizado mediante credenciais válidas. | RF001 |
| CA013 | Encerrar a sessão. | A sessão é encerrada e o acesso protegido exige nova autenticação. | RF002, RF003 |
| CA014 | Acessar uma funcionalidade protegida sem autenticação. | O acesso é impedido. | RF003, RNF008 |
| CA015 | Cadastrar, consultar e editar clientes. | As operações válidas são realizadas corretamente. | RF004, RF005, RF008 |
| CA016 | Cadastrar e gerenciar veículos vinculados a clientes. | Os vínculos são preservados e as operações respeitam a integridade dos dados. | RF006, RF007, RF008 |
| CA017 | Cadastrar um cliente durante a criação de um agendamento. | O cliente é cadastrado e vinculado sem abandonar o fluxo. | RF009 |
| CA018 | Criar um agendamento com múltiplos serviços. | Os serviços são associados e a duração e o valor total são calculados corretamente. | RF013, RF014, RF015, RF016 |
| CA019 | Tentar confirmar um agendamento sobreposto a outro ativo. | A confirmação é impedida. | RF017, RF018 |
| CA020 | Consultar, alterar e cancelar agendamentos. | As operações respeitam os períodos e as regras aplicáveis. | RF019, RF020 |
| CA021 | Atualizar a situação de um agendamento. | A alteração respeita os estados e as transições definidos. | RF021 |
| CA022 | Alterar o preço ou a duração de um serviço já utilizado em agendamento. | Os valores históricos do agendamento permanecem preservados. | RF022 |
| CA023 | Criar um orçamento com múltiplos serviços. | Os itens são registrados e o valor total é calculado corretamente. | RF023, RF024, RF025 |
| CA024 | Gerar um orçamento em texto e PDF. | Os dois formatos são disponibilizados com os dados correspondentes. | RF026, RF027 |
| CA025 | Consultar um orçamento anterior após alteração do preço de um serviço. | O orçamento permanece disponível com os valores originalmente registrados. | RF028, RF029 |
| CA026 | Registrar receitas e despesas manualmente. | Os lançamentos são armazenados com natureza e origem identificadas. | RF030, RF031, RF033, RF034 |
| CA027 | Consultar movimentações financeiras por período. | São apresentados os registros correspondentes ao período selecionado. | RF032 |
| CA028 | Concluir um serviço. | Uma receita pendente vinculada ao serviço ou evento correspondente é gerada. | RF035 |
| CA029 | Confirmar o recebimento de uma receita pendente. | O lançamento existente passa para recebido e registra a data da confirmação. | RF036, RF037 |
| CA030 | Processar novamente o mesmo evento de conclusão. | Nenhuma receita automática duplicada é gerada. | RF038 |
| CA031 | Consultar receitas pendentes e recebidas. | Os valores são apresentados separadamente. | RF039 |
| CA032 | Consultar o saldo financeiro realizado. | O saldo corresponde às receitas recebidas menos as despesas registradas no período. | RF040 |
| CA033 | Solicitar a criação de um backup manual. | O backup é criado e o resultado da operação é informado. | RF041, RF044 |
| CA034 | Executar a rotina de backup automático. | O backup é criado conforme a periodicidade definida. | RF042 |
| CA035 | Restaurar um backup válido em ambiente controlado. | Os dados são recuperados conforme o procedimento definido, com aviso prévio quando necessário e informação do resultado. | RF043, RF044, RNF009 |

Os critérios do protótipo relacionados às funcionalidades de serviços continuam aplicáveis à versão funcional completa, com as adaptações necessárias para contemplar autenticação e integridade histórica.

Os critérios dependentes de decisões pendentes deverão ser refinados após a resolução dessas questões.

A existência de um critério de aceitação não significa que o requisito correspondente tenha sido implementado ou testado.

## 10. Pendências para detalhamento e validação

As pendências representam questões que ainda necessitam de definição antes da implementação integral das funcionalidades relacionadas.

Os identificadores P01 a P15 foram preservados para manter a rastreabilidade com a versão anterior da ERS.

### 10.1. Pendências da especificação

| ID | Questão pendente | Descrição | Referência |
|---|---|---|---|
| P01 | Campos obrigatórios do cliente | Definir os dados exigidos no cadastro, como nome e telefone. | PN016 |
| P02 | Identificação e campos do veículo | Definir atributos como placa, modelo e marca. | PN017 |
| P03 | Política de exclusão | Definir quando excluir, inativar ou cancelar registros, preservando sua integridade. | PN014 |
| P04 | Expediente e intervalos | Definir dias, horários, pausas e intervalos entre atendimentos. | PN001, PN002 |
| P05 | Duração e quantidades | Definir a multiplicação da duração pela quantidade e o tratamento de serviços simultâneos ou em etapas. | PN019 |
| P06 | Situações do agendamento | Definir os estados e as transições dos agendamentos e dos serviços. | PN004 |
| P07 | Alterações e cancelamentos | Definir os impactos na disponibilidade e no financeiro. | PN003, PN015 |
| P08 | Pagamentos parciais | Definir pagamentos parciais, parcelas e múltiplas formas de pagamento. | PN005, PN006 |
| P09 | Despesas e categorias | Definir campos, categorias e eventual armazenamento de comprovantes. | PN021 |
| P10 | Período financeiro | Definir as datas utilizadas nos relatórios financeiros. | PN022 |
| P11 | Backup automático | Definir periodicidade, local, retenção, proteção e tratamento de falhas. | PN010, PN011, PN012, PN024 |
| P12 | Credenciais | Definir política de senha e recuperação de acesso. | PN013 |
| P13 | Orçamentos | Definir validade, numeração, estados, descontos, dados exibidos e eventual conversão em agendamentos. | PN007, PN008, PN009, PN023 |
| P14 | Veículo no agendamento | Confirmar se todo agendamento deverá estar associado a um veículo específico. | PN018 |
| P15 | Navegadores e dispositivos | Definir os ambientes prioritários para validação da aplicação web. | — |
| P16 | Conclusão de múltiplos serviços | Definir a relação entre a conclusão dos itens, a conclusão do agendamento e a geração automática de receitas. | PN020 |
| P17 | Cadastro de cliente sem veículo | Confirmar se será permitido cadastrar um cliente sem cadastrar um veículo naquele momento. | RN005 |
| P18 | Validação dos serviços | Definir limites, formatos e critérios adicionais para descrição, preço e duração. | RN016, RN042 |

### 10.2. Pendências prioritárias para o protótipo

Antes da implementação do protótipo inicial, deverão ser definidos os aspectos que afetam diretamente o módulo de serviços.

| Pendência | Aspecto a definir |
|---|---|
| P03 | Política provisória de exclusão ou inativação dos serviços fictícios. |
| P18 | Campos obrigatórios, formatos e limites de validação. |
| P15 | Ambiente mínimo de execução e verificação das interfaces do protótipo. |

As demais pendências poderão ser detalhadas conforme o desenvolvimento dos módulos correspondentes.

### 10.3. Controle das pendências

As pendências de negócio deverão ser mantidas no documento DOC-DF-04.

As referências apresentadas nesta especificação permitem identificar os requisitos afetados por essas questões.

Quando uma pendência for resolvida, deverão ser avaliados os impactos sobre:

- Requisitos funcionais.
- Requisitos não funcionais.
- Regras de negócio.
- Modelagem de dados.
- Arquitetura.
- Implementação.
- Critérios de aceitação.
- Casos de teste.

Nenhuma pendência deverá ser interpretada como uma decisão aprovada antes de sua definição e registro.

## 11. Rastreabilidade e manutenção

### 11.1. Identificação dos requisitos

Cada requisito possui um identificador único que deverá ser utilizado nos documentos relacionados, nas tarefas de desenvolvimento e nos casos de teste.

Os identificadores existentes deverão ser preservados sempre que possível.

Novos requisitos deverão receber identificadores próprios.

### 11.2. Rastreabilidade documental

A rastreabilidade deverá permitir identificar a relação entre:

- Necessidades do negócio.
- Escopo do sistema.
- Requisitos funcionais.
- Requisitos não funcionais.
- Regras de negócio.
- Modelagem de dados.
- Implementação.
- Critérios de aceitação.
- Casos de teste.

Exemplo de rastreabilidade:

| Requisito | Regra de negócio | Critério de aceitação |
|---|---|---|
| RF012 | RN016, RN042 | CA001, CA005, CA006 |
| RF018 | RN014, RN015 | CA019 |
| RF022 | RN017 | CA022 |
| RF029 | RN022 | CA025 |
| RF035 | RN026, RN027, RN030, RN031 | CA028 |
| RF037 | RN028, RN029 | CA029 |
| RF038 | RN030, RN031 | CA030 |
| RF040 | RN033 | CA032 |

A tabela apresenta exemplos de rastreabilidade. As relações completas deverão ser complementadas durante a elaboração dos casos de uso e do plano de testes.

### 11.3. Gerenciamento de alterações

As alterações nesta especificação deverão ser realizadas conforme a estratégia GitHub Flow adotada pelo projeto.

Cada alteração deverá considerar:

1. Identificação da necessidade de mudança.
2. Avaliação dos requisitos afetados.
3. Avaliação das regras de negócio relacionadas.
4. Atualização dos documentos dependentes.
5. Revisão dos critérios de aceitação.
6. Registro das alterações por meio de commits.
7. Revisão e integração por meio de Pull Request.

### 11.4. Situação dos requisitos

A existência de um requisito nesta especificação não significa que ele esteja implementado.

Os requisitos deverão ser acompanhados durante o desenvolvimento, distinguindo, quando aplicável:

- Especificado.
- Pendente de detalhamento.
- Validado.
- Em implementação.
- Implementado.
- Testado.

O acompanhamento da implementação deverá ser registrado em instrumento de planejamento específico.

## 12. Referências

- INTERNATIONAL ORGANIZATION FOR STANDARDIZATION. **ISO/IEC/IEEE 29148:2018 — Systems and software engineering: Life cycle processes — Requirements engineering**. Disponível em: https://www.iso.org/standard/72089.html. Acesso registrado na versão anterior: 08 dez. 2026.
- IEEE. **ISO/IEC/IEEE 29148-2018 — Requirements engineering**. Disponível em: https://standards.ieee.org/ieee/29148/6937/. Acesso registrado na versão anterior: 08 dez. 2026.
- NASA. **Systems Engineering Handbook — Appendix C: How to Write a Good Requirement**. Disponível em: https://www.nasa.gov/reference/system-engineering-handbook-appendix/. Acesso registrado na versão anterior: 08 dez. 2026.

> Nota metodológica: as referências orientam a organização e a qualidade da especificação. Este documento não declara conformidade formal ou certificação segundo a ISO/IEC/IEEE 29148.

---

**Status:** minuta para revisão e validação. Esta especificação não constitui uma linha de base definitiva até a conclusão do processo de validação.
