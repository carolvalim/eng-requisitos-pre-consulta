# 🏁 Projeto VEM — Arquitetura Orientada a Agentes

> **Filosofia:** Do problema real ao deploy em produção — unindo metodologias para formar engenheiros, não digitadores de código.

Este projeto utiliza a metodologia **AI-First Engineering**, integrando **Engenharia de Requisitos**, **Spec-Driven Development (SDD)** e as diretrizes de simplicidade **Karpathy-style**. O objetivo é transformar problemas reais em MVPs resilientes através de uma linha de montagem estruturada entre humanos e agentes de IA.

## 🏗️ Arquitetura Padrão Ouro

Este projeto separa a aplicação clássica dos componentes de inteligência:

* **Agente (`/agente`):** Lógica proativa e plugins de ação.
* **Memory (`/rag`):** Consulta a base de conhecimento (PDFs/MDs) para evitar alucinações.
* **Tools (`mcp_server.py`):** Protocolo MCP para acesso seguro ao banco de dados SQLite local.

## 🗺️ Mapa da Memória (RAG)

Os arquivos em `/rag/memoria/` e os `.md` da raiz são a Única Fonte da Verdade.

1. **`00-README.md` (Ponto de Partida):** Consolidação metodológica e governança do projeto (Vibe Engineering Method).
2. **`01-NORTH_STAR.md` (Intenção e Limites):** Define o objetivo central do Sistema Inteligente de Pré-Consulta Médica, seus limites e critérios de sucesso.
3. **`02-DERS_MESTRE.md` (Contrato Técnico Vivo):** Contrato técnico vivo do projeto contendo requisitos funcionais, não funcionais, regras de negócio e rastreabilidade.
4. **`03-FRONTEND_GUIDE.md` (Diretrizes do José):** Guia para construção da experiência do paciente e dos painéis clínicos seguindo Glassmorphism e WCAG.
5. **`04-BACKEND_GUIDE.md` (Diretrizes da Ana):** Guia para implementação do motor Flask/SQLite, persistência dos dados clínicos e geração do resumo estruturado.
6. **`05-FINDINGS.md` (Memória e Diário de Autocura):** Registro de erros, decisões técnicas e aprendizado contínuo do projeto.
7. **`06-WIREFRAME_IDEAS.md` (Arquitetura Visual):** Wireframes, fluxos e arquitetura visual do sistema de pré-consulta médica.
8. **`SCHEMA.md` (Constituição dos Dados):** Contrato oficial dos dados clínicos e administrativos do sistema.
9. **`VIBE_MANIFEST.md` (Regras Inegociáveis):** Governança técnica e regras obrigatórias da arquitetura.
10. **`CLAUDE.md` (Configurações de Sistema e Personas):** Manual operacional dos agentes do projeto.
11. **`SKILL.md` (Biblioteca de Padrões Técnicos):** Base de conhecimento contendo WCAG, LGPD, AAA e demais padrões utilizados.
12. **`PROMPTS.md` (Repositório de Prompts Mestres):** Biblioteca oficial de prompts para execução das fases do VEM.
13. **`VCC_TEMPLATE.md` (Contrato de Sessão):** Canvas obrigatório para planejamento e rastreabilidade das sessões.

## 🛂 Protocolo de Agentes (Skills)

Ao operar neste repositório, a IA assume papéis específicos para garantir a separação de responsabilidades:

* **José (Frontend):** Interfaces modernas, responsivas e acessíveis (WCAG POUR).
* **Ana (Backend):** Persistência, APIs, banco de dados e geração dos resumos clínicos.
* **Maria (Auditora):** Revisão de conformidade LGPD, privacidade de dados médicos e qualidade dos requisitos.
* **Tiago (QA):** Testes unitários, integração e validação AAA.

## ⚖️ Regras Karpathy Inegociáveis

* **Pense antes de codar:** Explicite suposições e aponte ambiguidades antes de gerar código.
* **Regra 80/20:** Entregue 80% do valor com 20% do código.
* **Mudanças Cirúrgicas:** Altere apenas as linhas necessárias.
* **Proteção de Dados:** Todo tratamento de informações clínicas deve respeitar LGPD.
* **Sem Diagnóstico Automatizado:** O sistema organiza informações médicas, mas não substitui avaliação profissional.
* **JSON is Law:** O SCHEMA é soberano.

## 🔄 Fluxo de Operação (SDD)

1. **Contexto:** Preencha um **VCC** para cada sessão.
2. **Build:** Execução pelas personas seguindo rigorosamente o `SCHEMA.md`.
3. **Check:** Validação manual e automatizada.
4. **Ship:** Entrega após atualização da documentação e dos aprendizados.

## 📚 Guias de Estilo e Boas Práticas

### 1. Engenharia de Requisitos e Especificação

* **Spec-Driven Development (SDD)**: O padrão ouro para especificação de requisitos.
* **Engenharia de Requisitos (Artur Rezende):** Base para modelagem, rastreabilidade e controle dos requisitos.

### 2. Desenvolvimento de Software e Arquitetura

* **Karpathy Guidelines**
* **Commit-Based Development**
* **The Missing Semester of Your CS Education**
* **Multica AI**
* **Multica Agent Skills**
* **Arquitetura MCP**
* **Arquitetura RAG**

### 3. Design e Experiência do Usuário (UI/UX)

* **Glassmorphism**
* **Golden Ratio Layouts**
* **Material Design**
* **Human Interface Guidelines**
* **WCAG**

## ⚙️ Instalação do modo Caveman

A instalação do modo **Caveman** permanece exatamente igual ao documento original.

### 🛠️ Requisitos Iniciais

* Node.js ≥ 18

### 🚀 Opções de Instalação

#### Opção A – Plugin Global

```bash
marketplace add juliusbrussee/caveman
marketplace install juliusbrussee/caveman
```

#### Opção B – Projeto

```bash
npx caveman-code@latest init

npx caveman-code@latest init --append
```

### 🎮 Como Ativar

* `/caveman`
* "talk like caveman"

### 📚 Fundamentação Teórica e Metodológica

* Engenharia de Requisitos
* Spec-Driven Development (SDD)
* MASP e PDCA
* Arquitetura de Agentes
* MCP + RAG
* Governança via VCC
* JSON is Law
* Mudanças Cirúrgicas
* Regra 80/20
* LGPD aplicada à saúde
* WCAG e acessibilidade digital

### 🩺 Estudo de Caso do Projeto

O Sistema Inteligente de Pré-Consulta Médica tem como objetivo permitir que pacientes preencham informações clínicas antes do atendimento, incluindo sintomas, histórico médico, medicamentos em uso e alergias.

O sistema organiza automaticamente essas informações e gera um resumo clínico estruturado para o médico antes da consulta, reduzindo tempo de triagem e aumentando a qualidade do atendimento.

Todo o desenvolvimento deve permanecer alinhado ao North Star:

**"Receber informações clínicas estruturadas antes da consulta para permitir atendimentos mais rápidos, organizados e eficientes."**
