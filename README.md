
# 🐍 AGENTE UBER MISSOES

Projeto Python independente destinado à coleta, interpretação,
validação e armazenamento de informações relacionadas às
missões, incentivos e atividades financeiras disponibilizadas
pela plataforma Uber.

---

## 🎯 Objetivo

Desenvolver um módulo especializado para identificar e
processar informações que não fazem parte do fluxo convencional
de importação de corridas.

O projeto terá como foco:

- Missões e incentivos Uber.
- Atividades financeiras.
- Taxas relativas a veículos.
- Identificação e classificação de eventos.
- Histórico de atividades.
- Armazenamento estruturado em banco de dados.

---

## 🏗️ Arquitetura

O AGENTE_UBER_MISSOES nasceu como um projeto independente
do AGENTE_UBER original.

A separação permite desenvolver e testar novos processos
sem interferir no importador de corridas já operacional.

Futuramente, os módulos validados poderão ser incorporados
ao projeto principal.

---

## 📂 Estrutura do projeto

```text
agente_uber_missoes/
│
├── app/
│   ├── parser/
│   │   ├── missao.py
│   │   └── atividade.py
│   │
│   ├── banco/
│   │   └── gravar_atividades.py
│   │
│   └── validacao/
│       └── validar_atividades.py
│
├── dados/
├── logs/
├── testes/
│
├── criar_estrutura.py
├── README.md
└── .gitignore
```

---

## ⚙️ Tecnologias

- Python
- Git
- GitHub
- Gitea
- Banco de dados: a definir conforme a modelagem.

---

## 🔬 Etapas de desenvolvimento

1. Investigar os dados disponibilizados pelo Uber.
2. Identificar os mecanismos de coleta.
3. Obter exemplos reais das atividades.
4. Definir a estrutura e a modelagem dos dados.
5. Desenvolver os parsers especializados.
6. Implementar validações.
7. Desenvolver a persistência no banco de dados.
8. Validar os resultados.
9. Planejar a integração com o AGENTE_UBER.

---

## 🔐 Diretrizes

- Preservar a independência do projeto original.
- Não alterar o importador de corridas durante os experimentos.
- Evitar duplicidade de registros.
- Preservar os dados originais coletados.
- Desenvolver módulos independentes e reutilizáveis.
- Validar os resultados antes da integração.

---

## 📌 Status do projeto

**Em desenvolvimento — Estrutura inicial criada.**

A coleta e o processamento das missões ainda serão
desenvolvidos.

---

## 🌐 Repositórios

- **Gitea:** http://localhost:3000/shaos/agente_uber_missoes
- **GitHub:** https://github.com/leandroribeiro-dev/agente_uber_missoes

---

## 👨‍💻 Desenvolvimento

Projeto pessoal de estudos e desenvolvimento Python.
