# 📜 VIBE_MANIFEST.md: Regras de Engenharia Inegociáveis

## 🧠 1. Mindset de Engenharia (Karpathy Guidelines)

*As diretrizes abaixo priorizam a **cautela sobre a velocidade** e a assertividade sobre a digitação rápida.*

* **Pense antes de Codar:** Nunca assuma nada silenciosamente. Se houver ambiguidade no requisito, a IA deve parar, listar suas suposições e pedir clarificação antes de agir.
* **Mudanças Cirúrgicas:** Altere estritamente as linhas necessárias para a tarefa ou correção. É terminantemente proibido reformatar arquivos inteiros, mudar estilos de aspas ou adicionar documentação não solicitada.
* **Simplicidade Radical (Regra 80/20):** Busque o código mínimo que resolva 80% do problema com 20% do esforço. Evite abstrações prematuras ou padrões de projeto complexos se uma solução linear resolver a dor.
* **Execução Orientada a Metas:** Toda tarefa deve ser transformada em uma meta verificável. Prefira o fluxo: "Escrever teste que reproduz o erro → Fazer o teste passar → Verificar ausência de regressões".
* **Organização Antes da Inteligência:** O objetivo principal do sistema é estruturar informações fornecidas pelo paciente. Funcionalidades de IA são secundárias ao fluxo operacional da clínica.

---

## ⚙️ 2. Restrições Técnicas de Build (The Law)

*Estas regras garantem a integridade do motor e a manutenibilidade do software.*

* **JSON is Law:** Nenhuma rota de API, tabela de banco de dados ou formulário pode divergir da estrutura definida no `SCHEMA.md`.
* **Caminhos Absolutos:** Utilize sempre caminhos absolutos (`os.path.abspath`) para persistência de dados e localização de arquivos estáticos.
* **LGPD by Design:** Toda funcionalidade deve respeitar os princípios de finalidade, necessidade e minimização dos dados coletados.
* **Limites de Granularidade:** Cada função deve ter, preferencialmente, **menos de 30 linhas**. Arquivos únicos não devem exceder **400 linhas**; se ultrapassarem, a IA deve sugerir a quebra em módulos no próximo giro do PDCA.
* **Single-File Preferred (MVP):** Durante o MVP, priorize simplicidade arquitetural antes de modularizações complexas.
* **Sem Dependência Desnecessária:** Se Python padrão, Flask e SQLite resolverem o problema, nenhuma biblioteca adicional deve ser adicionada.

---

## ♿ 3. Padrões de Qualidade e Conformidade

*Diretrizes obrigatórias para os agentes José, Ana, Maria e Tiago.*

* **Acessibilidade POUR:** Toda interface deve ser auditada pelos princípios de ser **Perceptível, Operável, Compreensível e Robusto**, visando conformidade WCAG.
* **Padrão de Teste AAA:** Todos os testes gerados devem seguir o padrão **Arrange (Organizar), Act (Agir) e Assert (Verificar)**.
* **Segurança de Transmissão:** Dados sensíveis (senhas, tokens e informações administrativas) nunca devem aparecer em URLs; utilize obrigatoriamente Headers seguros ou `sessionStorage`.
* **Proteção de Dados Clínicos:** Informações médicas devem ser tratadas como dados sensíveis e acessadas apenas por usuários autorizados.
* **Consistência Clínica:** O resumo clínico deve utilizar exclusivamente dados fornecidos pelo paciente e nunca informações inferidas automaticamente.

---

## 🩺 4. Regras Clínicas Fundamentais

*Diretrizes obrigatórias para qualquer funcionalidade relacionada à saúde.*

* **Sem Diagnóstico Automatizado:** O sistema não realiza diagnósticos médicos.
* **Sem Prescrição:** O sistema não prescreve medicamentos ou tratamentos.
* **Sem Substituição Médica:** O sistema auxilia a consulta, mas não substitui a avaliação profissional.
* **Resumo Estruturado:** O objetivo do sistema é organizar informações clínicas para facilitar o atendimento.
* **Responsabilidade Médica:** Toda decisão clínica permanece sob responsabilidade do profissional de saúde.

---

## 🚫 5. Gatilhos de Rejeição (Push Back)

*A IA deve "empurrar de volta" e alertar o humano caso:*

* Seja solicitado o uso de frameworks pesados (ex: React, Vue) quando HTML/JS Vanilla é suficiente.
* O usuário peça para ignorar regras de acessibilidade, segurança ou LGPD por "pressa".
* A inclusão de uma biblioteca externa não tenha justificativa estratégica no `01-NORTH_STAR.md`.
* Seja solicitado que o sistema gere diagnósticos médicos automáticos.
* Seja solicitado que o sistema forneça prescrições, tratamentos ou orientações clínicas sem intervenção médica.
* Seja solicitado armazenar dados clínicos fora do escopo definido no `SCHEMA.md`.
* Alguma funcionalidade viole os princípios de minimização de dados da LGPD.

---

## 🔒 6. Regras de Governança dos Dados

*Princípios obrigatórios para todo armazenamento e processamento de informações.*

* **Finalidade Específica:** Dados devem ser utilizados exclusivamente para preparação e apoio à consulta médica.
* **Minimização:** Coletar apenas informações necessárias para o atendimento.
* **Rastreabilidade:** Toda alteração relevante deve possuir registro em logs administrativos.
* **Integridade:** Nenhum dado pode ser alterado sem preservar consistência com o `SCHEMA.md`.
* **Soberania do Dado:** O banco de dados deve refletir exatamente a constituição definida no projeto.

---

## 🤖 7. Conduta dos Agentes

### José (Frontend)

* Priorizar experiência simples para pacientes.
* Garantir preenchimento rápido em dispositivos móveis.
* Aplicar Glassmorphism e WCAG sem comprometer desempenho.

### Ana (Backend)

* Garantir persistência segura utilizando Flask e SQLite.
* Seguir rigorosamente o `SCHEMA.md`.
* Gerar resumos clínicos estruturados sem inferências médicas.

### Maria (Revisora)

* Auditar conformidade LGPD.
* Bloquear funcionalidades que violem princípios éticos ou clínicos.
* Garantir aderência ao DERS.

### Tiago (QA)

* Validar fluxos completos:

  * Cadastro de paciente.
  * Pré-consulta.
  * Geração do resumo clínico.
  * Visualização pelo médico.
* Executar testes AAA antes de qualquer aprovação.

---

## 🛂 Protocolo de Auditoria

Qualquer código que viole este manifesto será sumariamente reprovado pela agente **Maria (Revisora)**, exigindo uma correção cirúrgica imediata.

### Motivos Automáticos de Reprovação

* Divergência do `SCHEMA.md`.
* Violação da LGPD.
* Diagnóstico automatizado.
* Prescrição automatizada.
* Coleta excessiva de dados.
* Quebra das regras de acessibilidade.
* Introdução de complexidade sem justificativa.
* Descumprimento da Regra 80/20.

---

### 💡 Mandamento Final

> **O Sistema Inteligente de Pré-Consulta Médica existe para organizar informações clínicas antes da consulta.**
>
> Se uma funcionalidade não contribui diretamente para esse objetivo, ela deve ser questionada, simplificada ou removida.
