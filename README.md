
# FlowDetail

**Sistema web para gestão de serviços de estética automotiva.**

**Versão:** Beta 1.0  
**Status:** Protótipo funcional validado  
**Instituição:** IFRN — Campus Caicó  
**Curso:** Técnico em Informática para Internet  

**Autor:** Christian Kallil Dantas Farah

## 1. Sobre o projeto

O FlowDetail é um sistema web desenvolvido para auxiliar na organização e administração de pequenos negócios do segmento de estética automotiva.

O projeto surgiu a partir da experiência prática com a administração de uma estética automotiva de pequeno porte e da necessidade de centralizar informações, organizar serviços, controlar movimentações financeiras e facilitar a elaboração de orçamentos.

## 2. Contexto acadêmico

O projeto é desenvolvido individualmente no contexto do curso Técnico em Informática para Internet do IFRN — Campus Caicó.

Também é utilizado para aplicação prática dos conhecimentos de Git e GitHub abordados na disciplina de Tópicos Específicos I.

O projeto também é utilizado para avaliação na disciplina TIN.1780 — Programação de Aplicação Web, ministrada pelo professor Romerito Campos de Andrade, com foco na aplicação prática de Flask, Jinja2 e JavaScript.

Sua continuidade está relacionada ao Projeto Integrador (PI) e à possibilidade de aproveitamento em atividades de Prática Profissional (PP), mediante validação acadêmica.

## 3. Funcionalidades da Beta 1.0

A versão inicial contempla:

- Página inicial do sistema.
- Cadastro de serviços.
- Listagem de serviços.
- Edição de serviços.
- Exclusão de serviços.
- Confirmação de exclusão com JavaScript.
- Validação dos dados informados.
- Persistência de dados com SQLite.
- Mensagens de sucesso e erro.
- Testes automatizados do módulo de serviços.

O módulo de serviços permite registrar a descrição, o preço e a duração estimada de cada serviço.

## 4. Funcionalidades futuras

- Gerenciamento de clientes e veículos.
- Agendamento de serviços.
- Controle financeiro.
- Elaboração de orçamentos.
- Exportação de orçamentos em PDF.
- Autenticação de usuários.
- Backups manuais e automáticos.

Essas funcionalidades pertencem ao escopo geral do projeto, mas não estão implementadas na Beta 1.0.

## 5. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Lógica da aplicação |
| Flask | Desenvolvimento web |
| SQLite | Persistência de dados |
| HTML | Estrutura das interfaces |
| CSS | Estilização |
| JavaScript | Interatividade |
| Jinja | Renderização de templates |
| unittest | Testes automatizados |
| Git | Controle de versões |
| GitHub | Hospedagem e gerenciamento do repositório |

## 6. Estrutura do projeto

```text
FlowDetail/
├── Docs/
│   ├── 01-visao-geral.md
│   ├── 02-escopo.md
│   ├── 03-especificacao-requisitos.md
│   ├── 04-regras-negocio.md
│   ├── 10-fluxo-git.md
│   └── 11-evidencias-git.md
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
├── templates/
│   ├── index.html
│   ├── servicos.html
│   └── editar_servico.html
├── tests/
│   └── test_servicos.py
├── .gitignore
├── app.py
├── database.py
├── requirements.txt
└── README.md
```

O diretório `instance/`, contendo o banco de dados SQLite, é criado automaticamente durante a execução e não é versionado.

## 7. Instalação e execução

### Pré-requisitos

- Git.
- Python 3.
- Terminal de comandos.

O ambiente utilizado no desenvolvimento foi Windows, com Python 3.14.7 e Flask 3.1.3.

### Clonar o repositório

```powershell
git clone https://github.com/kchristian08/FlowDetail.git
cd FlowDetail
```

### Criar o ambiente virtual

```powershell
py -3.14 -m venv .venv
```

### Ativar o ambiente virtual no Windows

```powershell
.\.venv\Scripts\Activate.ps1
```

### Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

### Executar a aplicação

```powershell
python app.py
```

Acesse no navegador:

http://127.0.0.1:5000

O banco de dados será inicializado automaticamente.

## 8. Testes automatizados

Os testes utilizam a biblioteca unittest e o cliente de testes do Flask.

Para executar:

```powershell
python -m unittest discover -s tests -v
```

### Resultado registrado em 15/12/2026

| Indicador | Resultado |
|---|---:|
| Testes executados | 12 |
| Testes aprovados | 12 |
| Falhas | 0 |
| Erros | 0 |
| Taxa de aprovação | 100% |
| Tempo de execução | 1,492 s |

Os testes utilizam bancos SQLite temporários, preservando os registros do ambiente de desenvolvimento.

A interação com a confirmação de exclusão em JavaScript foi verificada manualmente.

## 9. Gerenciamento de versões

O projeto utiliza GitHub Flow como estratégia de controle de versões.

O processo contempla:

- Branch principal main.
- Branches específicas para cada alteração.
- Commits pequenos e objetivos.
- Publicação das branches no GitHub.
- Criação e revisão de Pull Requests.
- Integração mediante merge commits.
- Sincronização do ambiente local.

### Convenções utilizadas

| Prefixo | Finalidade |
|---|---|
| docs/ | Documentação |
| feat/ | Funcionalidades |
| fix/ | Correções |
| test/ | Testes |
| refactor/ | Refatoração |

A implementação também utiliza os tipos de commit feat, fix, docs, test, style e chore.

## 10. Documentação

| Documento | Descrição |
|---|---|
| [Visão geral](Docs/01-visao-geral.md) | Apresentação e objetivos |
| [Escopo](Docs/02-escopo.md) | Delimitação do projeto |
| [Requisitos](Docs/03-especificacao-requisitos.md) | Especificação de requisitos |
| [Regras de negócio](Docs/04-regras-negocio.md) | Regras do sistema |
| [Fluxo Git](Docs/10-fluxo-git.md) | Estratégia de versionamento |
| [Evidências Git](Docs/11-evidencias-git.md) | Evidências de utilização do Git e GitHub |

## 11. Limitações da versão

A Beta 1.0 é um protótipo acadêmico destinado à execução local e à utilização de dados fictícios.

A versão não possui autenticação, controle de acesso ou mecanismos completos de segurança para disponibilização pública.

As funcionalidades do escopo geral serão desenvolvidas gradualmente nas próximas versões.

## 12. Status do desenvolvimento

- [x] Planejamento e documentação inicial.
- [x] Definição do fluxo GitHub Flow.
- [x] Configuração do ambiente.
- [x] Desenvolvimento da aplicação Flask.
- [x] Implementação da interface.
- [x] Integração com SQLite.
- [x] CRUD de serviços.
- [x] Confirmação de exclusão com JavaScript.
- [x] Testes automatizados.
- [ ] Implementação dos demais módulos.
- [ ] Validação da versão completa do sistema.

---

*FlowDetail — Organização e gestão para a estética automotiva.*
