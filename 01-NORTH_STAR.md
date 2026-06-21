# 01-NORTH_STAR.md: Intenção e Limites do Projeto

## 🎯 1. Intenção Central (The North Star)

Uma única frase que define o sucesso absoluto do projeto.

R:Coletar e organizar automaticamente os sintomas, histórico médico e informações clínicas do paciente antes da consulta, entregando ao médico um resumo estruturado para otimizar o atendimento.

## 😫 2. O Problema Real (A Dor)

Qual é a dor do mundo real que estamos resolvendo?

R:Médicos e clínicas gastam parte significativa do tempo da consulta coletando informações básicas, histórico médico, medicamentos em uso e sintomas do paciente. Esse processo reduz o tempo disponível para análise clínica e tomada de decisão, além de gerar informações incompletas ou desorganizadas. Como resultado, o atendimento se torna menos eficiente e a experiência do paciente é prejudicada.

## 👥 3. Público-Alvo (As Personas)

O sistema é desenhado para atender às necessidades específicas destes dois perfis:

João (O Paciente): Quer informar seus sintomas, histórico médico, alergias e medicamentos de forma rápida e intuitiva antes da consulta, evitando repetir informações durante o atendimento.

Ana (A Médica/Gestora da Clínica): Quer receber um resumo clínico organizado antes da consulta, permitindo compreender rapidamente o quadro do paciente e otimizar o tempo de atendimento.

## 🔍 4. Checklist de Descoberta (5 Questões)

Critérios fundamentais que a IA deve respeitar ao propor soluções:

Fonte do Dado: O próprio paciente por meio de formulários inteligentes acessados via navegador (web).

Entrega: Persistência imediata dos dados em banco de dados e geração automática de um resumo clínico estruturado para visualização pelo médico.

Regra de Ouro: O sistema deve reduzir ao máximo a coleta manual de informações durante a consulta presencial.

Resiliência: Deve garantir armazenamento seguro dos dados e recuperação das informações previamente enviadas pelo paciente.

Interface: Design moderno, intuitivo e otimizado para dispositivos móveis e desktop.

## 🚫 5. Limites e Fora de Escopo

Para evitar o "scope creep" e manter a simplicidade Karpathy-style.

NÃO faremos diagnósticos médicos automáticos.

NÃO substituiremos a avaliação clínica realizada pelo médico.

NÃO criaremos aplicativos para lojas (App Store/Play Store).

NÃO utilizaremos reconhecimento facial, reconhecimento de voz ou coleta automática de dados biométricos.

NÃO utilizaremos frameworks pesados (React/Vue) se o HTML Vanilla resolver.

## ⚖️ 6. Mindset de Simplicidade (Karpathy Style)

Este projeto segue a Regra 80/20: 80% do valor operacional será entregue com 20% do código.

Foco: Um formulário inteligente capaz de coletar sintomas, histórico médico, medicamentos em uso, alergias e informações básicas do paciente entrega todo o valor necessário para o MVP.

### 🛂 Instrução para a IA

"Antes de iniciar a Fase 2 (Requisitos), leia este arquivo. Qualquer funcionalidade sugerida que fira os limites do Item 5 ou o Mindset do Item 6 deve ser descartada imediatamente".
