# 🗺️ 06-WIREFRAME_IDEAS.md: Arquitetura Visual e Esboços

## 📑 1. Objetivo da Arquitetura

Este documento serve como o "esqueleto" e guia visual para a implementação. Ele garante a aplicação da **Regra 80/20** (foco no que entrega valor) e do princípio **Data-First**, onde a interface respeita rigorosamente o contrato do `SCHEMA.md`.

---

## 👥 2. Diagrama de Caso de Uso (DCU)

*Visão funcional de alto nível descrevendo quem faz o quê no sistema.*

```mermaid
useCaseDiagram
    actor "João (Paciente)" as J
    actor "Ana (Médica/Gestora)" as A
    
    package "Sistema Inteligente de Pré-Consulta Médica" {
        usecase "Preencher Pré-Consulta" as UC1
        usecase "Informar Sintomas" as UC2
        usecase "Registrar Histórico Médico" as UC3
        usecase "Visualizar Resumo Clínico" as UC4
        usecase "Gerenciar Pacientes" as UC5
    }
    
    J --> UC1
    UC1 ..> UC2 : <<include>>
    UC1 ..> UC3 : <<include>>
    
    A --> UC4
    A --> UC5
```

---

## 📱 3. Wireframe: Tela do João (Mobile-First)

*Foco: Preenchimento rápido e intuitivo da pré-consulta com design Glassmorphism.*

**Estrutura Visual:**

1. **Header:** Nome da clínica, logotipo e mensagem de boas-vindas.

2. **Card Central (Glassmorphism):**

   * Fundo com `blur` e borda fina branca.
   * `paciente_nome`: Input com label visível.
   * `paciente_data_nascimento`: Campo de data.
   * `paciente_telefone`: Input com máscara opcional.
   * `paciente_email`: Input com validação de formato.

3. **Questionário de Saúde:**

   * `sintomas_principais`: Campo de texto orientado.
   * `historico_medico`: Área de descrição.
   * `medicamentos_em_uso`: Lista de medicamentos.
   * `alergias`: Campo de preenchimento livre.

4. **Termo de Consentimento:**

   * Checkbox obrigatório para tratamento dos dados médicos conforme LGPD.

5. **Botão CTA:**

   * "Enviar Pré-Consulta" (Cor sólida para alto contraste AAA).

---

## 🖥️ 4. Wireframe: Painel da Ana (Desktop Admin)

*Foco: Visualização rápida das informações clínicas e gestão dos pacientes.*

**Estrutura Visual:**

1. **Dashboard:**

   * Total de pré-consultas recebidas.
   * Consultas agendadas para o dia.
   * Pacientes aguardando atendimento.

2. **Tabela de Dados:**

   * Colunas: Nome | Data da Pré-Consulta | Sintoma Principal | Status | Médico Responsável.

3. **Painel de Resumo Clínico:**

   * Exibição organizada de:

     * Sintomas.
     * Histórico médico.
     * Medicamentos em uso.
     * Alergias.
     * Observações adicionais.

4. **Barra de Ação:**

   * Botão "Visualizar Resumo Completo".
   * Botão "Atualizar Status da Consulta".

---

## 🔄 5. Diagrama de Sequência (Fluxo de Dados)

*Detalhamento da interação entre o paciente e o motor da Ana.*

```mermaid
sequenceDiagram
    participant J as Paciente (Frontend)
    participant S as Flask Server (Ana)
    participant DB as SQLite (database.db)
    
    J->>S: POST /api/pre-consulta (JSON Payload)
    Note over S: Valida contra o SCHEMA.md
    S->>DB: INSERT INTO pacientes
    S->>DB: INSERT INTO pre_consultas
    DB-->>S: Confirmação de persistência
    S->>S: Gera resumo clínico estruturado
    S-->>J: Status 200 (Pré-consulta enviada)
```

---

## 🎨 6. Mock Data e Estética (The Vibe)

Para validar a interface antes da conexão real com o backend, o Agente José deve usar:

* **Paleta de Cores:** Gradientes lineares suaves (Deep Blue, Teal e Purple) transmitindo confiança e profissionalismo.
* **Comportamento:** Ao concluir o envio, o formulário deve desaparecer com uma transição suave, exibindo uma tela de confirmação informando que a pré-consulta foi recebida com sucesso.
* **Feedback Visual:** Exibir um ícone de confirmação (SVG embutido) acompanhado de uma mensagem tranquilizadora ao paciente.
* **Resiliência:** A interface deve carregar apenas ativos locais para garantir desempenho e independência de serviços externos.

---

### 🛂 Instrução para a IA

> *"José, use este wireframe como base inegociável para o `index.html`. Não adicione elementos que aumentem a complexidade sem gerar valor clínico. Ana, certifique-se de que o motor backend suporte exatamente o fluxo descrito no Diagrama de Sequência e respeite integralmente o SCHEMA.md."*
