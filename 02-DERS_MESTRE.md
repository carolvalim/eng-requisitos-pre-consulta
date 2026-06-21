# 📝 02-DERS_MESTRE.md: Especificação Mestre de Requisitos

## 📑 1. Identificação e Controle de Versão

* **Projeto:** Sistema Inteligente de Pré-Consulta Médica.
* **Versão:** 1.0 (Baseada no VEM).
* **Responsáveis:** Equipe de Engenharia.
* **Histórico:** Consolidação inicial pós-North Star.

---

## 🎯 2. Visão Geral e Escopo

* **Objetivo Central:** Coletar e organizar automaticamente informações clínicas do paciente antes da consulta para gerar um resumo estruturado ao médico.
* **Público-Alvo:** **João** (Paciente que deseja preencher informações de forma rápida e intuitiva) e **Ana** (Médica/Gestora que precisa receber dados clínicos organizados).
* **Fora de Escopo:** Aplicativos nativos, diagnósticos médicos automáticos, reconhecimento facial e biometria (Princípio Karpathy contra o *bloat*).

---

## 👥 3. Requisitos de Usuário (RU)

*Descrições abstratas das necessidades, escritas em linguagem natural para stakeholders.*

* **RU01:** O paciente deseja informar seus sintomas e histórico médico antes da consulta de forma simples e rápida.
* **RU02:** O médico deseja receber um resumo clínico estruturado antes do atendimento presencial.
* **RU03:** A clínica deseja manter os dados dos pacientes organizados para facilitar a gestão das consultas.

---

## ⚙️ 4. Requisitos de Sistema (RS)

*Detalhamento técnico das funções para orientar a implementação pela IA.*

* **RS01:** O sistema deve validar os campos obrigatórios do cadastro do paciente antes do envio das informações.
* **RS02:** O motor de persistência deve armazenar dados clínicos e históricos de pacientes em banco de dados estruturado.
* **RS03:** O sistema deve gerar automaticamente um resumo clínico consolidado com base nas respostas fornecidas pelo paciente.
* **RS04:** O sistema deve permitir a visualização das informações do paciente por usuários autorizados da clínica.

---

## ✅ 5. Requisitos Funcionais (RF) e Priorização

*Funcionalidades específicas mapeadas por prioridade.*

| ID       | Descrição do Requisito                                         | Tipo | Prioridade     | Critério de Aceite (Sucesso)                                          |
| :------- | :------------------------------------------------------------- | :--- | :------------- | :-------------------------------------------------------------------- |
| **RF01** | Realizar cadastro de pacientes.                                | RS   | **Essencial**  | Paciente cadastrado com sucesso e dados persistidos.                  |
| **RF02** | Coletar sintomas por meio de questionário inteligente.         | RS   | **Essencial**  | Respostas armazenadas e associadas ao paciente.                       |
| **RF03** | Registrar histórico médico do paciente.                        | RS   | **Essencial**  | Histórico salvo e disponível para consulta.                           |
| **RF04** | Registrar medicamentos em uso.                                 | RS   | **Importante** | Lista de medicamentos vinculada ao prontuário pré-consulta.           |
| **RF05** | Registrar alergias conhecidas.                                 | RS   | **Importante** | Informações armazenadas e destacadas no resumo clínico.               |
| **RF06** | Gerar resumo clínico estruturado para o médico.                | RS   | **Essencial**  | Resumo exibido antes da consulta contendo informações relevantes.     |
| **RF07** | Disponibilizar dashboard para gestão de pacientes e consultas. | RS   | **Importante** | Profissional autorizado visualiza lista de pacientes e pré-consultas. |

> **Legenda de Prioridade:**
>
> * **Essencial:** Imprescindível para o funcionamento básico (Regra 80/20).
> * **Importante:** O sistema opera sem ele, mas com lacunas de controle.
> * **Desejável:** Funcionalidades acessórias para versões futuras (Giro do PDCA).

---

## 📏 6. Regras de Negócio (RN)

*Restrições que controlam a operação e a integridade do sistema.*

| ID       | Descrição da Regra                                                                                        | Requisito Relacionado |
| :------- | :-------------------------------------------------------------------------------------------------------- | :-------------------- |
| **RN01** | Cada pré-consulta deve estar vinculada a um único paciente cadastrado.                                    | RF01                  |
| **RN02** | Os campos obrigatórios definidos pela clínica devem ser preenchidos antes da finalização do questionário. | RF02                  |
| **RN03** | Medicamentos, alergias e histórico médico devem compor automaticamente o resumo clínico.                  | RF06                  |
| **RN04** | Somente usuários autorizados podem acessar os dados clínicos dos pacientes.                               | RS04                  |

---

## 🛡️ 7. Requisitos Não Funcionais (RNF)

*Atributos de qualidade seguindo o modelo **FURPS**.*

| ID        | Nome / Atributo    | Categoria      | Prioridade     | Descrição Técnica                                                             |
| :-------- | :----------------- | :------------- | :------------- | :---------------------------------------------------------------------------- |
| **RNF01** | Baixa Latência     | Performance    | **Essencial**  | Resposta das operações principais em menos de 2 segundos.                     |
| **RNF02** | Acessibilidade     | Usabilidade    | **Importante** | Seguir princípios **POUR** (WCAG).                                            |
| **RNF03** | Segurança de Dados | Confiabilidade | **Essencial**  | Proteger dados sensíveis dos pacientes com autenticação e controle de acesso. |
| **RNF04** | Responsividade     | Usabilidade    | **Essencial**  | Interface otimizada para dispositivos móveis e desktop.                       |
| **RNF05** | Disponibilidade    | Confiabilidade | **Importante** | Garantir acesso contínuo ao sistema durante o horário operacional da clínica. |

---

## ⚖️ 8. Diretrizes Karpathy de Implementação (VEM)

*Instruções comportamentais inegociáveis para a IA José e Ana.*

1. **Pense antes de codar:** Explicite suposições no `FINDINGS.md` se o RF for ambíguo.
2. **Simplicidade Radical:** Implementar o código mínimo necessário para satisfazer os requisitos do MVP.
3. **Mudanças Cirúrgicas:** Ao corrigir erros ou adicionar funcionalidades, altere apenas os módulos diretamente impactados.
4. **Sem Diagnóstico Automatizado:** O sistema organiza informações clínicas, mas não realiza diagnósticos ou recomendações médicas.

---

## 🔗 9. Matriz de Rastreabilidade Simples

*Mapeamento para garantir que nenhum objetivo do North Star foi esquecido.*

* **RU01** → RF01, RF02, RF03, RF04, RF05.
* **RU02** → RF06, RN03, RNF01.
* **RU03** → RF07, RS04, RN04.

---

**💡 Instrução para a IA:** Se durante o desenvolvimento for solicitada uma função que não esteja listada neste documento, você deve "empurrar de volta" (*push back*) citando a soberania do DERS e da Regra 80/20.
