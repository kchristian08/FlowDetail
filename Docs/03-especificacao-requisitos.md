# Especificação de Requisitos de Software (ERS) — DetailFlow

| Campo | Informação |
|---|---|
| Projeto | DetailFlow (nome provisório) |
| Documento | DF-ERS-001 |
| Versão | 0.3 — minuta para validação |
| Data | 08/12/2026 |
| Situação | Em elaboração; sujeita à validação com o proprietário e o orientador |

## Histórico de versões

- **0.1:** levantamento inicial do objetivo, escopo e funcionalidades.
- **0.2:** decisões sobre usuário único, conflitos de agenda, múltiplos serviços, financeiro e orçamentos.
- **0.3:** autenticação, duração calculada pelos serviços, cadastro rápido de clientes, backup manual/automático e ciclo de receitas pendentes/recebidas.

## 1. Introdução

### 1.1 Objetivo

Este documento registra os requisitos funcionais, não funcionais e as regras de negócio identificados para o DetailFlow. Serve como referência para análise, modelagem, implementação e testes. Os requisitos representam o entendimento atual e deverão ser revisados conforme o levantamento evoluir.

### 1.2 Objetivo do sistema

O DetailFlow pretende apoiar o gerenciamento de uma pequena empresa de estética automotiva, reunindo o controle de clientes, veículos, serviços, agendamentos, orçamentos e movimentações financeiras.

A primeira versão será destinada ao proprietário do negócio, em ambiente local. A possibilidade de adaptar ou disponibilizar o sistema futuramente para outras estéticas automotivas e lava-jatos é uma perspectiva de evolução, não uma funcionalidade obrigatória da primeira versão.

### 1.3 Convenções

- **RF:** requisito funcional.
- **RNF:** requisito não funcional.
- **RN:** regra de negócio.
- **P:** pendência de detalhamento.
- “O sistema deverá” expressa uma necessidade especificada, ainda sujeita à validação.

## 2. Visão geral

### 2.1 Usuário

A primeira versão terá um único usuário administrativo: o proprietário do negócio. O acesso será protegido por autenticação. Não estão previstos múltiplos funcionários, perfis ou níveis de permissão nesta versão.

### 2.2 Ambiente previsto

- Aplicação web, inicialmente executada em ambiente local no computador do proprietário.
- Interface em português do Brasil.
- Valores monetários em reais (R$).
- A tecnologia ainda não foi definida. Python, Flask, HTML, CSS, JavaScript e SQLite são alternativas iniciais em avaliação, não decisões aprovadas.

### 2.3 Escopo inicial

1. Autenticação do proprietário.
2. Cadastro e consulta de clientes e veículos.
3. Cadastro e manutenção de serviços.
4. Criação e gerenciamento de agendamentos.
5. Seleção de vários serviços por agendamento.
6. Verificação de disponibilidade e prevenção de sobreposição.
7. Orçamentos em texto e PDF.
8. Lançamentos manuais de receitas e despesas.
9. Geração automática de receitas ao concluir serviços.
10. Acompanhamento de receitas pendentes e recebidas.
11. Consultas financeiras.
12. Backups manuais e automáticos e restauração.

### 2.4 Fora do escopo inicial

Agendamento público pelo cliente; envio automático por WhatsApp; integração com meios de pagamento; controle de estoque; aplicativo móvel nativo; hospedagem em nuvem e acesso remoto; assinatura/planos comerciais; gestão de várias empresas; múltiplos usuários e níveis de acesso. Esses itens poderão ser avaliados futuramente.

## 3. Requisitos funcionais

### 3.1 Autenticação e acesso

| ID | Requisito |
|---|---|
| RF001 | O sistema deverá permitir que o proprietário acesse as funcionalidades administrativas por autenticação. |
| RF002 | O sistema deverá permitir que o proprietário encerre sua sessão. |
| RF003 | O sistema deverá restringir o acesso aos dados e às funcionalidades administrativas a sessões autenticadas. |

### 3.2 Clientes e veículos

| ID | Requisito |
|---|---|
| RF004 | O sistema deverá permitir cadastrar clientes. |
| RF005 | O sistema deverá permitir consultar e editar clientes, além de excluí-los ou inativá-los conforme política de integridade a definir. |
| RF006 | O sistema deverá permitir cadastrar veículos vinculados a clientes. |
| RF007 | O sistema deverá permitir consultar e editar veículos, além de excluí-los ou inativá-los respeitando vínculos existentes. |
| RF008 | O sistema deverá permitir localizar clientes e consultar seus veículos associados. |
| RF009 | Durante a criação de um agendamento, o sistema deverá permitir cadastrar rapidamente um cliente ainda não cadastrado, sem abandonar o fluxo. |

### 3.3 Serviços

| ID | Requisito |
|---|---|
| RF010 | O sistema deverá permitir cadastrar serviços oferecidos pelo negócio. |
| RF011 | O sistema deverá permitir consultar e editar serviços, além de excluí-los ou inativá-los respeitando registros históricos. |
| RF012 | O cadastro de cada serviço deverá armazenar, no mínimo, descrição, preço e duração prevista. |

### 3.4 Agendamentos

| ID | Requisito |
|---|---|
| RF013 | O sistema deverá permitir criar agendamentos vinculados a um cliente. |
| RF014 | O sistema deverá permitir selecionar um ou mais serviços por agendamento. |
| RF015 | O sistema deverá calcular a duração total do agendamento pela soma das durações dos serviços selecionados. |
| RF016 | O sistema deverá calcular o valor total previsto a partir dos serviços selecionados e das quantidades, quando aplicável. |
| RF017 | O sistema deverá verificar a disponibilidade do período antes de confirmar o agendamento. |
| RF018 | O sistema deverá impedir a confirmação de agendamentos com sobreposição de horário com outro agendamento ativo. |
| RF019 | O sistema deverá permitir consultar agendamentos por data ou período. |
| RF020 | O sistema deverá permitir alterar e cancelar agendamentos. |
| RF021 | O sistema deverá permitir atualizar a situação de um agendamento, incluindo sua conclusão. |
| RF022 | O sistema deverá preservar, nos itens do agendamento, o preço e a duração considerados no momento da criação. |

### 3.5 Orçamentos

| ID | Requisito |
|---|---|
| RF023 | O sistema deverá permitir criar um orçamento para um cliente. |
| RF024 | O sistema deverá permitir incluir um ou mais serviços em um orçamento. |
| RF025 | O sistema deverá calcular e apresentar o valor total do orçamento. |
| RF026 | O sistema deverá gerar uma versão textual do orçamento para consulta e compartilhamento pelo usuário. |
| RF027 | O sistema deverá permitir exportar o orçamento em PDF. |
| RF028 | O sistema deverá permitir consultar orçamentos anteriores. |
| RF029 | O sistema deverá preservar os preços registrados no orçamento no momento de sua emissão. |

### 3.6 Financeiro

| ID | Requisito |
|---|---|
| RF030 | O sistema deverá permitir registrar receitas manualmente. |
| RF031 | O sistema deverá permitir registrar despesas manualmente. |
| RF032 | O sistema deverá permitir consultar movimentações financeiras por período. |
| RF033 | O sistema deverá identificar a natureza da movimentação como receita ou despesa. |
| RF034 | O sistema deverá identificar a origem da movimentação como manual ou automática. |
| RF035 | Ao marcar um serviço como concluído, o sistema deverá gerar automaticamente uma receita pendente vinculada ao serviço. |
| RF036 | O sistema deverá permitir confirmar o recebimento de uma receita pendente. |
| RF037 | Após a confirmação do pagamento, o sistema deverá atualizar a receita para recebida e registrar a data da confirmação. |
| RF038 | O sistema deverá impedir a geração duplicada de receitas automáticas para o mesmo evento de conclusão. |
| RF039 | O sistema deverá apresentar separadamente valores pendentes e valores efetivamente recebidos. |
| RF040 | O sistema deverá calcular o saldo realizado de um período considerando receitas recebidas menos despesas registradas, sem incluir receitas pendentes como valores recebidos. |

### 3.7 Backup e restauração

| ID | Requisito |
|---|---|
| RF041 | O sistema deverá permitir iniciar a criação de backup manualmente. |
| RF042 | O sistema deverá realizar backups automáticos conforme periodicidade a definir. |
| RF043 | O sistema deverá permitir restaurar dados a partir de um backup disponível. |
| RF044 | O sistema deverá informar o resultado de operações de backup e restauração. |

## 4. Requisitos não funcionais

| ID | Requisito |
|---|---|
| RNF001 | A primeira versão deverá funcionar em ambiente local. |
| RNF002 | A interface deverá apresentar textos e mensagens em português do Brasil. |
| RNF003 | Valores monetários deverão ser apresentados em reais (R$), com formatação brasileira. |
| RNF004 | Dados cadastrados deverão permanecer disponíveis após o encerramento e a reabertura da aplicação. |
| RNF005 | O sistema deverá validar os dados informados antes de concluir operações de cadastro ou alteração. |
| RNF006 | O sistema deverá apresentar mensagens que permitam compreender erros e problemas ocorridos. |
| RNF007 | A implementação deverá ser organizada de forma modular, facilitando manutenção e evolução. |
| RNF008 | O acesso aos dados administrativos deverá ser protegido por autenticação. |
| RNF009 | O sistema deverá oferecer mecanismos de backup e restauração para reduzir o risco de perda de dados. |
| RNF010 | A interface deverá adaptar sua apresentação a diferentes tamanhos de tela compatíveis com a aplicação web. |

Os requisitos não funcionais deverão ser refinados com critérios de verificação mensuráveis quando plataforma, ambiente e implementação forem definidos.

## 5. Regras de negócio

| ID | Regra |
|---|---|
| RN001 | Cada veículo deverá estar vinculado a um cliente cadastrado. |
| RN002 | Todo agendamento deverá estar vinculado a um cliente cadastrado. |
| RN003 | Todo agendamento deverá possuir data e período de atendimento definidos. |
| RN004 | Todo orçamento deverá conter pelo menos um serviço ou item. |
| RN005 | Valores monetários de serviços, orçamentos e movimentações não poderão ser negativos. |
| RN006 | Uma despesa representa uma saída financeira. |
| RN007 | Uma receita representa um valor a receber ou recebido, conforme sua situação. |
| RN008 | O saldo realizado de um período será a diferença entre receitas recebidas e despesas registradas no período. |
| RN009 | O orçamento deverá preservar os preços considerados no momento de sua emissão. |
| RN010 | A duração prevista do agendamento será a soma das durações dos serviços selecionados, considerando quantidades quando aplicável. |
| RN011 | Dois agendamentos ativos não poderão ocupar períodos sobrepostos. |
| RN012 | Todo agendamento deverá possuir pelo menos um serviço selecionado. |
| RN013 | O cliente deverá estar cadastrado para ser associado ao agendamento; o cadastro poderá ser feito durante o fluxo de criação. |
| RN014 | Os itens do agendamento deverão preservar preço e duração considerados no momento da criação. |
| RN015 | Cada receita automática deverá manter referência ao serviço ou evento que a originou. |
| RN016 | O sistema deverá impedir receitas automáticas duplicadas para o mesmo evento de conclusão. |
| RN017 | Somente o proprietário autenticado poderá acessar as funcionalidades administrativas da primeira versão. |
| RN018 | A conclusão de um serviço deverá gerar receita pendente, não recebida automaticamente. |
| RN019 | A receita pendente somente passará à situação recebida após confirmação do pagamento. |
| RN020 | Receitas pendentes não serão contabilizadas como valores efetivamente recebidos no saldo realizado. |

## 6. Dados principais previstos

| Entidade | Responsabilidade |
|---|---|
| User | Dados necessários à autenticação do proprietário. |
| Client | Dados dos clientes. |
| Vehicle | Veículos e vínculo com clientes. |
| Service | Serviços oferecidos, incluindo preço e duração prevista. |
| Appointment | Dados gerais do agendamento: cliente, data, horário e situação. |
| AppointmentItem | Serviços selecionados no agendamento, quantidade, preço e duração considerados. |
| Quote | Dados gerais e emissão do orçamento. |
| QuoteItem | Serviços e valores que compõem o orçamento. |
| FinancialTransaction | Receitas e despesas, situação, origem e referência ao evento relacionado. |
| Backup | Controle dos backups realizados, como data, tipo e resultado. |

Esta é uma visão conceitual inicial. Atributos, cardinalidades e restrições de integridade serão detalhados no documento de modelagem de dados.

## 7. Restrições e premissas

1. A primeira versão atenderá um único negócio e um único usuário administrativo.
2. O ambiente inicial de execução será local.
3. A aplicação será web; isso não implica hospedagem pública ou acesso pela internet na primeira versão.
4. A duração do agendamento será calculada a partir das durações cadastradas para os serviços selecionados.
5. Os valores históricos de agendamentos e orçamentos deverão ser preservados.
6. O fluxo financeiro distinguirá serviço concluído, receita pendente e receita recebida.
7. A tecnologia de implementação ainda não está definida.
8. O nome DetailFlow é provisório e poderá ser alterado.

## 8. Critérios gerais de aceitação

A implementação deverá demonstrar, no mínimo, que:

- o proprietário consegue autenticar-se e encerrar a sessão;
- clientes, veículos e serviços podem ser cadastrados;
- é possível criar um agendamento com vários serviços;
- a duração total corresponde à soma das durações dos serviços;
- agendamentos sobrepostos são impedidos;
- um cliente pode ser cadastrado durante o fluxo de agendamento;
- orçamentos podem ser gerados em texto e PDF e consultados posteriormente;
- receitas e despesas podem ser registradas manualmente;
- a conclusão de um serviço gera uma receita pendente sem duplicidade;
- a confirmação do pagamento atualiza a receita para recebida;
- o resumo financeiro distingue valores pendentes de recebidos;
- backups manuais e automáticos podem ser criados e os dados restaurados.

Os critérios deverão ser desdobrados em casos de teste no plano de testes.

## 9. Pendências para detalhamento e validação

| ID | Questão pendente | Observação |
|---|---|---|
| P01 | Campos obrigatórios do cliente | Definir dados exigidos, como nome e telefone. |
| P02 | Identificação e campos do veículo | Definir atributos como placa, modelo e marca. |
| P03 | Política de exclusão | Definir quando excluir e quando apenas inativar registros. |
| P04 | Expediente e intervalos | Definir dias, horários de funcionamento e pausas. |
| P05 | Duração e quantidades | Confirmar multiplicação da duração pela quantidade e tratamento de serviços simultâneos ou em etapas. |
| P06 | Situações do agendamento | Definir estados como agendado, confirmado, em andamento, concluído e cancelado. |
| P07 | Alterações e cancelamentos | Definir impactos na disponibilidade e no financeiro. |
| P08 | Pagamento parcial | Definir aceitação de pagamentos parciais, parcelas e múltiplas formas de pagamento. |
| P09 | Despesas e categorias | Definir campos, categorias e anexos de comprovantes. |
| P10 | Período financeiro | Definir qual data será usada nos relatórios para cada tipo de movimentação. |
| P11 | Backup automático | Definir periodicidade, local, retenção e tratamento de falhas. |
| P12 | Credenciais | Definir política de senha e eventual recuperação de acesso. |
| P13 | Orçamentos | Definir validade, numeração, dados exibidos e estados. |
| P14 | Veículo no agendamento | Confirmar se todo agendamento deverá estar associado a um veículo específico. |
| P15 | Navegadores e dispositivos | Definir ambientes prioritários para validação. |

## 10. Rastreabilidade e manutenção

Cada requisito possui identificador único para referência em casos de uso, tarefas e testes. Quando um requisito for alterado, deverá ser registrado o histórico, atualizada a versão e avaliados os impactos em regras de negócio, dados, casos de uso e testes. A documentação deverá permanecer coerente com o comportamento efetivamente implementado.

## 11. Referências

- INTERNATIONAL ORGANIZATION FOR STANDARDIZATION. **ISO/IEC/IEEE 29148:2018 — Systems and software engineering: Life cycle processes — Requirements engineering**. Disponível em: https://www.iso.org/standard/72089.html. Acesso em: 08 dez. 2026.
- IEEE. **ISO/IEC/IEEE 29148-2018 — Requirements engineering**. Disponível em: https://standards.ieee.org/ieee/29148/6937/. Acesso em: 08 dez. 2026.
- NASA. **Systems Engineering Handbook — Appendix C: How to Write a Good Requirement**. Disponível em: https://www.nasa.gov/reference/system-engineering-handbook-appendix/. Acesso em: 08 dez. 2026.

> **Nota metodológica:** as referências orientam a organização e a qualidade da especificação. Este documento não declara conformidade formal ou certificação segundo a ISO/IEC/IEEE 29148. Trata-se de uma minuta que deverá ser validada antes de ser considerada uma linha de base definitiva.
