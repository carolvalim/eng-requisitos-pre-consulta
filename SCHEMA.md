# 📊 SCHEMA.md: Constituição dos Dados e Contratos de API

## 📑 1. Identificação do Modelo

**Projeto:** Sistema Inteligente de Pré-Consulta Médica
**Arquiteta de Dados:** Ana (Backend)
**Revisora:** Maria (Conformidade/LGPD)
**Versão:** 1.0

---

## 🏛️ 2. Entidades e Atributos (The Law)

*Esta tabela define os campos que serão persistidos no banco de dados SQLite local. Nenhuma implementação pode adicionar campos "enfeite" fora desta lista.*

### 👤 Tabela: `pacientes`

| Campo                      | Tipo     | Restrição    | Descrição                              |
| :------------------------- | :------- | :----------- | :------------------------------------- |
| `id`                       | Integer  | Primary Key  | Identificador único autoincremento.    |
| `paciente_nome`            | String   | Not Null     | Nome completo informado pelo paciente. |
| `paciente_data_nascimento` | Date     | Not Null     | Data de nascimento do paciente.        |
| `paciente_telefone`        | String   | Not Null     | Telefone para contato.                 |
| `paciente_email`           | String   | Not Null     | E-mail do paciente.                    |
| `timestamp`                | DateTime | Default: NOW | Data e hora do cadastro.               |

---

### 🩺 Tabela: `pre_consultas`

| Campo                 | Tipo     | Restrição           | Descrição                               |
| :-------------------- | :------- | :------------------ | :-------------------------------------- |
| `id`                  | Integer  | Primary Key         | Identificador único autoincremento.     |
| `paciente_id`         | Integer  | Foreign Key         | Referência ao paciente.                 |
| `sintomas_principais` | Text     | Not Null            | Sintomas descritos pelo paciente.       |
| `historico_medico`    | Text     | Nullable            | Histórico médico relevante.             |
| `medicamentos_em_uso` | Text     | Nullable            | Medicamentos utilizados atualmente.     |
| `alergias`            | Text     | Nullable            | Alergias informadas pelo paciente.      |
| `resumo_clinico`      | Text     | Not Null            | Resumo estruturado gerado pelo sistema. |
| `status`              | String   | Default: 'PENDENTE' | Situação da pré-consulta.               |
| `timestamp`           | DateTime | Default: NOW        | Data e hora do envio.                   |

---

## 📜 3. Contrato de API (JSON is Law)

*Este é o formato exato que as requisições e respostas devem seguir para garantir consistência entre Frontend, Backend e Banco de Dados.*

### 📥 Entrada (POST /api/pre-consulta)

```json
{
  "paciente_nome": "string",
  "paciente_data_nascimento": "YYYY-MM-DD",
  "paciente_telefone": "string",
  "paciente_email": "string",
  "sintomas_principais": "string",
  "historico_medico": "string",
  "medicamentos_em_uso": "string",
  "alergias": "string"
}
```

### 📤 Saída (GET /api/pacientes)

```json
[
  {
    "id": 1,
    "paciente_nome": "Maria Souza",
    "status": "PENDENTE",
    "timestamp": "2026-06-09T14:30:00Z"
  }
]
```

### 📤 Saída (GET /api/pre-consultas)

```json
[
  {
    "id": 1,
    "paciente_nome": "Maria Souza",
    "sintomas_principais": "Dor de cabeça e febre",
    "status": "PENDENTE",
    "timestamp": "2026-06-09T14:30:00Z"
  }
]
```

### 📤 Saída (GET /api/pre-consulta/{id})

```json
{
  "id": 1,
  "paciente_nome": "Maria Souza",
  "paciente_data_nascimento": "1985-04-20",
  "paciente_telefone": "(31)99999-9999",
  "paciente_email": "maria@email.com",
  "sintomas_principais": "Dor de cabeça e febre",
  "historico_medico": "Hipertensão controlada",
  "medicamentos_em_uso": "Losartana 50mg",
  "alergias": "Penicilina",
  "resumo_clinico": "Paciente relata dor de cabeça e febre. Histórico de hipertensão controlada. Faz uso de Losartana 50mg. Alergia relatada à penicilina.",
  "status": "PENDENTE",
  "timestamp": "2026-06-09T14:30:00Z"
}
```

---

## 🛡️ 4. Regras de Integridade e Validação

1. **Campos Obrigatórios:** `paciente_nome`, `paciente_data_nascimento`, `paciente_telefone`, `paciente_email` e `sintomas_principais` são obrigatórios.

2. **LGPD:** Os dados coletados devem possuir finalidade exclusiva para organização da consulta médica.

3. **Consentimento:** Nenhuma pré-consulta poderá ser registrada sem aceite explícito do termo LGPD.

4. **Resumo Clínico:** O sistema deve gerar automaticamente um resumo estruturado utilizando apenas as informações fornecidas pelo paciente.

5. **Sem Diagnóstico:** O resumo clínico não pode conter diagnósticos, hipóteses diagnósticas ou recomendações médicas automáticas.

6. **Integridade:** Toda pré-consulta deve estar vinculada a um paciente válido através de `paciente_id`.

7. **Segurança:** Rotas administrativas exigem o Header `X-Admin-Token` definido no `PROMPTS.md`.

---

## 🛂 5. Protocolo de Governança para Agentes

* **Ana (Backend):** Você está proibida de criar tabelas, campos ou rotas que retornem dados fora deste esquema. Utilize exatamente os nomes definidos nesta constituição.

* **José (Frontend):** Os nomes dos `inputs`, formulários e chaves enviadas via `fetch()` devem corresponder exatamente aos campos definidos neste documento.

* **Maria (Auditora):** Reprove qualquer implementação que:

  * Adicione campos não documentados.
  * Colete dados sem finalidade clínica clara.
  * Gere diagnósticos automáticos.
  * Viole princípios da LGPD.

* **Tiago (QA):** Todos os testes devem validar a conformidade dos payloads com este contrato antes da persistência.

---

### 💡 Por que este arquivo é vital?

O `SCHEMA.md` elimina o desenvolvimento baseado em suposições e estabelece uma linguagem única para todo o projeto.

Ele garante que:

* O Frontend e o Backend utilizem exatamente os mesmos campos.
* O banco SQLite reflita fielmente os contratos da API.
* Os dados clínicos sejam coletados de forma organizada e consistente.
* O resumo clínico seja gerado a partir de uma estrutura previsível.
* O princípio **"JSON is Law"** seja respeitado em todas as fases do VEM.

Qualquer implementação que divergir deste documento deve ser considerada inválida.
