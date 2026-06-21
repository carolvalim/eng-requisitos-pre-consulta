# 🧠 05-FINDINGS.md: Memória Técnica e Log de Autocura

## 🎯 1. Propósito e Uso

Este arquivo é o **Cérebro de Recuperação** do projeto. Sempre que ocorrer um erro de execução, bug visual ou inconsistência de lógica, o erro deve ser colado aqui antes de solicitar a correção à IA.

**Protocolo de Autocura:**

1. Copie o erro/traceback do terminal ou console.
2. Cole na seção **"Log de Incidentes"** abaixo.
3. Invoque a IA com o comando: *"Analise os erros no FINDINGS.md, identifique a causa raiz e aplique uma correção cirúrgica no código"*.

---

## 📋 2. Log de Incidentes e Erros (The Log)

*Utilize esta tabela para registrar falhas técnicas e comportamentais da IA durante as sessões.*

| Data   | Sessão (VCC) | Descrição do Erro / Traceback | Causa Raiz                                      | Correção Cirúrgica Aplicada |
| :----- | :----------- | :---------------------------- | :---------------------------------------------- | :-------------------------- |
| [Data] | [ID-VCC]     | [Cole o erro aqui]            | [Ex: Divergência entre SCHEMA e banco de dados] | [Resumo da mudança]         |

---

## 🔬 3. Análise de Causa Raiz (Root Cause) e Padrões

*Espaço para Maria (Revisora) ou Tiago (QA) documentarem por que erros recorrentes estão acontecendo.*

* **Padrão Detectado:** (Ex: A IA insiste em criar campos diferentes dos definidos no `SCHEMA.md`).
* **Ação Preventiva:** (Ex: Reforçar a regra de "JSON is Law" no `BACKEND_GUIDE.md` e nos prompts dos agentes).
* **Padrão Detectado:** (Ex: Resumos clínicos sendo gerados sem considerar alergias ou medicamentos em uso).
* **Ação Preventiva:** Garantir validações obrigatórias antes da geração do resumo clínico.

---

## 💡 4. Decisões Técnicas e Trade-offs (Findings)

*Conforme as Karpathy Guidelines ("Think Before Coding"), registre aqui as premissas assumidas antes de grandes mudanças.*

* **Decisão:** Uso de SQLite puro sem ORM.

  * **Justificativa:** Garantir simplicidade, facilidade de manutenção e aderência à regra 80/20.

* **Decisão:** Design Glassmorphism Mobile-First.

  * **Justificativa:** Facilitar o preenchimento da pré-consulta pelo paciente em qualquer dispositivo.

* **Decisão:** Geração de resumo clínico estruturado.

  * **Justificativa:** Reduzir o tempo gasto pelo médico na coleta inicial de informações durante a consulta.

* **Decisão:** Não realizar diagnósticos automáticos.

  * **Justificativa:** O sistema atua como ferramenta de organização de informações clínicas, não como substituto da avaliação médica.

* **Decisão:** Painel Admin isolado com `sessionStorage` e X-Admin-Token.

  * **Justificativa:** Segurança e controle na exportação de CSV. Evitar parâmetros na URL por questões de vazamento de logs.

* **Decisão:** Autocura do Banco SQLite (Resiliência).

  * **Justificativa:** Garantir inicialização e reconstrução a quente em caso de banco corrompido, alinhado à exigência MVP offline.

---

## 🚧 5. Devedor Técnico e Lições Aprendidas

*O que ficou para o próximo giro do PDCA ou o que aprendemos que não deve ser repetido.*

1. **Lição:** Nunca permitir divergências entre os campos definidos no `SCHEMA.md` e os campos persistidos no banco de dados.

2. **Lição:** Garantir que informações críticas como alergias e medicamentos sejam destacadas visualmente no resumo clínico.

3. **Dívida:** Implementação futura de questionários adaptativos mais avançados baseados nos sintomas informados pelo paciente.

4. **Dívida:** Implementação futura de integração com sistemas de prontuário eletrônico e agendas médicas.

---

### 🛂 Instrução para a IA

> *"Antes de cada correção, consulte as seções 2 e 4 deste arquivo para garantir que a nova solução não repita erros do passado e mantenha as decisões arquiteturais já validadas"*.
