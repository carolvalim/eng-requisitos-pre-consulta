# 📑 Vibe-Coding Canvas (VCC) — Template Oficial

> **Como usar:** Copie este conteúdo para um novo arquivo (ex: `docs/vibes/YYYY-MM-DD-sessao-x.md`), preencha as seções antes de iniciar o prompt e revise na Seção 10 ao finalizar.

---

## 📅 Identificação da Sessão

* **Projeto:** Sistema Inteligente de Pré-Consulta Médica
* **Data:** 10/06/2026
* **Responsável:** Ana Carolina

---

## 🧠 1. Contexto do Problema

*Qual a dor real e o que já temos em mãos?*

* **A Dor:** Médicos gastam parte significativa da consulta coletando informações básicas e histórico do paciente. O sistema organiza previamente essas informações para tornar o atendimento mais eficiente.
* **O que já está pronto:**

  * [ ] 01-NORTH_STAR.md (Visão Estratégica)
  * [ ] 02-DERS_MESTRE.md (Requisitos)
  * [ ] SCHEMA.md (Dados - JSON is Law)
  * [ ] Código Existente: __________________
* **Fase do Ciclo de Vida (VEM):**

  * [ ] Fase 0 a 2: Concepção e Requisitos
  * [ ] Fase 3: Projeto e Arquitetura
  * [ ] Fase 4: Build - Prototype (José)
  * [ ] Fase 5: Build - Productize (Ana)
  * [ ] Fase 6: Build - Deploy (Piloto)

---

## 🤖 2. Papel da IA (Persona)

*Qual identidade a IA deve assumir nesta sessão?*

* [ ] **Arquiteta:** Desenha estrutura, fluxos clínicos e diagramas Mermaid.
* [ ] **Implementadora (José/Ana):** Desenvolve funcionalidades do sistema.
* [ ] **Revisora (Maria):** Audita conformidade LGPD e qualidade dos requisitos.
* [ ] **Testadora (Tiago):** Gera testes AAA e valida os fluxos da pré-consulta.

---

## 👤 3. Papel do Humano

*Qual o seu nível de controle sobre a máquina?*

* [ ] **Supervisor Ativo:** Revisa cada linha (Nível 9-10).

* [ ] **Validador Final:** Testa apenas o resultado (Nível 1-3).

* **Nível de Supervisão (0-10):** ____

* **Justificativa:** _____________________________

---

## 🚀 4. Prompt de Abertura (Seed Prompt)

*Cole aqui o prompt inicial exato para configurar a IA (use o PROMPTS.md como base).*

> ` `

---

## ⚙️ 5. Restrições Técnicas

*As "Hard Rules" da sessão para evitar over-engineering.*

* **Linguagem/Framework:** ____________________
* **Bibliotecas Proibidas:** ___________________
* **Tamanho Máximo de Arquivo:** 400 linhas.
* **Padrões Obrigatórios:**

  * [ ] Karpathy Style
  * [ ] Acessibilidade POUR
  * [ ] LGPD
  * [ ] JSON is Law
  * [ ] Offline-First

---

## ✅ 6. Critérios de Aceite para o "Vibe"

*O que define o sucesso desta sessão?*

* [ ] Código compila e roda sem tracebacks.
* [ ] Atende aos requisitos funcionais do DERS.
* [ ] Respeita integralmente o SCHEMA.md.
* [ ] Passa nos testes unitários AAA.
* [ ] Mantém conformidade LGPD.
* [ ] Testado manualmente (Desktop e Mobile).

---

## 🔄 7. Ciclo de Feedback e Rollback

* **Ritmo de Validação:**

  * [ ] A cada bloco
  * [ ] Por arquivo

* **Estratégia de Rollback (Plano B):**

  * [ ] `git revert` ou `git checkout`
  * [ ] Apagar bloco e solicitar correção cirúrgica
  * [ ] Backup local disponível

---

## 📦 8. Artefatos Esperados

* **Código:** _________________________________
* **Documentação:**

  * [ ] FINDINGS.md atualizado
  * [ ] DERS atualizado (quando necessário)
  * [ ] SCHEMA atualizado (quando necessário)

---

## 🛂 9. Checklist de Qualidade Karpathy

* [ ] A IA explicitou suposições antes de codar?
* [ ] A solução segue a Regra 80/20?
* [ ] As mudanças foram cirúrgicas (apenas o necessário)?
* [ ] Não foram criadas abstrações prematuras?
* [ ] O sistema continua simples de manter?

---

## 📝 10. Observações Pós-Sessão

*Preencher ao final da interação para alimentar a memória do projeto.*

* **O que funcionou:** _________________________
* **O que falhou:** ____________________________
* **Alucinações detectadas:** __________________
* **Lições Aprendidas:** _______________________
* **Próximo Passo:** ___________________________

---

### 🩺 Exemplos de Sessões

#### Exemplo 1 — José (Frontend)

**Objetivo:** Construir formulário inteligente de sintomas.

**Artefato Esperado:** `index.html`

**Critério de Aceite:** Paciente consegue preencher a pré-consulta em menos de 3 minutos pelo celular.

---

#### Exemplo 2 — Ana (Backend)

**Objetivo:** Criar API `/api/pre-consulta`.

**Artefato Esperado:** `app.py`

**Critério de Aceite:** Dados são persistidos corretamente no SQLite e o resumo clínico é gerado.

---

#### Exemplo 3 — Maria (Auditoria)

**Objetivo:** Validar conformidade LGPD.

**Artefato Esperado:** Relatório de auditoria.

**Critério de Aceite:** Nenhum dado clínico é coletado sem finalidade explícita.

---

#### Exemplo 4 — Tiago (QA)

**Objetivo:** Validar fluxo completo da pré-consulta.

**Artefato Esperado:** Testes AAA.

**Critério de Aceite:** Cadastro → Pré-consulta → Resumo Clínico → Dashboard funcionando sem falhas.

---

*Vibe Engineering Method (VEM) — Da coleta inteligente de informações clínicas ao atendimento médico eficiente.*
