/**
 * VEM Pré-Consulta — Lógica de Interface
 * Vanilla JS | Validação Client-Side | Acessibilidade
 * Persona: José (Frontend)
 */

document.addEventListener('DOMContentLoaded', () => {
    // Definir ano no footer
    document.getElementById('current-year').textContent = new Date().getFullYear();

    const form = document.getElementById('pre-consulta-form');
    const inputTelefone = document.getElementById('paciente_telefone');
    const btnSubmit = document.getElementById('btn-submit');
    const sectionForm = document.getElementById('section-form');
    const sectionConfirm = document.getElementById('section-confirm');
    const btnNewForm = document.getElementById('btn-new-form');
    const confirmFocus = document.getElementById('confirm-focus');

    // 1. Máscara de Telefone (Mobile Friendly)
    inputTelefone.addEventListener('input', (e) => {
        let value = e.target.value.replace(/\D/g, ''); // Remove não números
        if (value.length > 11) value = value.slice(0, 11); // Limite de 11 dígitos

        if (value.length > 2) {
            value = `(${value.slice(0, 2)}) ${value.slice(2)}`;
        }
        if (value.length > 9) {
            value = `${value.slice(0, 10)}-${value.slice(10)}`;
        }
        e.target.value = value;
    });

    // 2. Validação de Formulário Customizada
    const validateField = (field) => {
        const errorSpan = document.getElementById(`error-${field.name}`);
        let isValid = true;
        let errorMessage = '';

        if (field.hasAttribute('required') && !field.value.trim() && field.type !== 'checkbox') {
            isValid = false;
            errorMessage = 'Este campo é obrigatório.';
        } else if (field.type === 'email' && field.value) {
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailRegex.test(field.value)) {
                isValid = false;
                errorMessage = 'Por favor, insira um e-mail válido.';
            }
        } else if (field.type === 'tel' && field.value) {
            const phoneDigits = field.value.replace(/\D/g, '');
            if (phoneDigits.length < 10) {
                isValid = false;
                errorMessage = 'Telefone incompleto (mínimo 10 dígitos).';
            }
        } else if (field.type === 'checkbox' && field.hasAttribute('required') && !field.checked) {
            isValid = false;
            errorMessage = 'Você precisa autorizar o uso dos dados para continuar.';
        }

        // Atualizar estado visual e acessibilidade
        if (!isValid) {
            field.classList.add('error');
            field.setAttribute('aria-invalid', 'true');
            if(errorSpan) errorSpan.textContent = errorMessage;
        } else {
            field.classList.remove('error');
            field.removeAttribute('aria-invalid');
            if(errorSpan) errorSpan.textContent = '';
        }

        return isValid;
    };

    // Aplicar validação no blur (quando o usuário sai do campo)
    const inputs = form.querySelectorAll('input, textarea');
    inputs.forEach(input => {
        input.addEventListener('blur', () => validateField(input));
        // Limpar erro ao digitar
        input.addEventListener('input', () => {
            if (input.classList.contains('error')) {
                validateField(input);
            }
        });
    });

    // 3. Submissão do Formulário (Mock Data para Prototype)
    form.addEventListener('submit', (e) => {
        e.preventDefault();

        // Validar todos os campos
        let isFormValid = true;
        let firstInvalidField = null;

        inputs.forEach(input => {
            if (!validateField(input)) {
                isFormValid = false;
                if (!firstInvalidField) firstInvalidField = input;
            }
        });

        // Se houver erro, focar no primeiro campo inválido
        if (!isFormValid) {
            if (firstInvalidField) firstInvalidField.focus();
            return;
        }

        // Extrair dados (JSON is Law - espelho do SCHEMA.md)
        const formData = new FormData(form);
        const payload = {
            paciente_nome: formData.get('paciente_nome'),
            paciente_data_nascimento: formData.get('paciente_data_nascimento'),
            paciente_telefone: formData.get('paciente_telefone'),
            paciente_email: formData.get('paciente_email'),
            sintomas_principais: formData.get('sintomas_principais'),
            historico_medico: formData.get('historico_medico') || null,
            medicamentos_em_uso: formData.get('medicamentos_em_uso') || null,
            alergias: formData.get('alergias') || null
            // lgpd_consent não vai pro backend, é apenas gate de client-side
        };

        // UI: Estado de Loading
        btnSubmit.disabled = true;
        btnSubmit.classList.add('loading');
        
        // Log didático (Enviando ao motor Ana)
        console.log('📥 Preparando payload JSON (SCHEMA.md compliant):', payload);
        console.log('🔄 Enviando para /api/pre-consulta...');

        fetch('/api/pre-consulta', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        })
        .then(response => {
            if (!response.ok) {
                throw new Error('Erro na resposta do servidor.');
            }
            return response.json();
        })
        .then(data => {
            console.log('✅ Retorno 200/201 OK:', data.message);
            
            // Transição visual
            sectionForm.classList.add('hidden');
            sectionForm.setAttribute('aria-hidden', 'true');
            
            sectionConfirm.classList.remove('hidden');
            sectionConfirm.removeAttribute('aria-hidden');
            
            // Gerenciamento de foco para acessibilidade
            confirmFocus.focus();
            
            // Resetar formulário
            form.reset();
        })
        .catch(error => {
            console.error('❌ Erro no fetch:', error);
            alert('Houve um erro ao enviar sua pré-consulta. Verifique sua conexão e tente novamente.');
        })
        .finally(() => {
            btnSubmit.disabled = false;
            btnSubmit.classList.remove('loading');
        });
    });

    // 4. Voltar para o início
    btnNewForm.addEventListener('click', () => {
        sectionConfirm.classList.add('hidden');
        sectionConfirm.setAttribute('aria-hidden', 'true');
        
        sectionForm.classList.remove('hidden');
        sectionForm.removeAttribute('aria-hidden');
        
        // Focar no primeiro input
        const firstInput = document.getElementById('paciente_nome');
        if (firstInput) firstInput.focus();
    });
});
