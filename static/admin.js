document.addEventListener('DOMContentLoaded', () => {
    const loginSection = document.getElementById('section-login');
    const dashboardSection = document.getElementById('section-dashboard');
    const loginForm = document.getElementById('login-form');
    const tokenInput = document.getElementById('admin_token');
    const tableBody = document.getElementById('table-body');
    const statTotal = document.getElementById('stat-total');
    const btnRefresh = document.getElementById('btn-refresh');
    const btnLogout = document.getElementById('btn-logout');
    const btnExport = document.getElementById('btn-export');

    // Verifica se já está logado na sessão (sessionStorage é isolado por aba, mais seguro que localStorage)
    const storedToken = sessionStorage.getItem('vem_admin_token');
    if (storedToken) {
        showDashboard(storedToken);
    }

    loginForm.addEventListener('submit', (e) => {
        e.preventDefault();
        const token = tokenInput.value.trim();
        if (token) {
            // Testa o token fazendo uma requisição real
            fetchData(token)
                .then(success => {
                    if (success) {
                        sessionStorage.setItem('vem_admin_token', token);
                        showDashboard(token);
                    } else {
                        alert('Acesso Negado: Token inválido.');
                        tokenInput.value = '';
                    }
                });
        }
    });

    btnLogout.addEventListener('click', () => {
        sessionStorage.removeItem('vem_admin_token');
        dashboardSection.classList.add('hidden');
        btnLogout.classList.add('hidden');
        loginSection.classList.remove('hidden');
        tableBody.innerHTML = '';
        statTotal.textContent = '0';
        tokenInput.value = '';
    });

    btnRefresh.addEventListener('click', () => {
        const token = sessionStorage.getItem('vem_admin_token');
        if (token) fetchData(token);
    });

    btnExport.addEventListener('click', () => {
        const token = sessionStorage.getItem('vem_admin_token');
        if (!token) return;

        // Fetch API for download to include custom header
        fetch('/api/exportar-csv', {
            method: 'GET',
            headers: { 'X-Admin-Token': token }
        })
        .then(response => {
            if (!response.ok) throw new Error('Falha na exportação');
            return response.blob();
        })
        .then(blob => {
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = 'pre_consultas_export.csv';
            document.body.appendChild(a);
            a.click();
            window.URL.revokeObjectURL(url);
            a.remove();
        })
        .catch(err => alert('Erro ao exportar CSV.'));
    });

    function showDashboard(token) {
        loginSection.classList.add('hidden');
        dashboardSection.classList.remove('hidden');
        btnLogout.classList.remove('hidden');
        if (tableBody.innerHTML === '') {
            fetchData(token);
        }
    }

    async function fetchData(token) {
        try {
            const response = await fetch('/api/pre-consultas', {
                method: 'GET',
                headers: { 'X-Admin-Token': token }
            });

            if (!response.ok) {
                return false;
            }

            const data = await response.json();
            renderTable(data);
            statTotal.textContent = data.length;
            return true;
        } catch (error) {
            console.error('Erro de conexão:', error);
            return false;
        }
    }

    function renderTable(data) {
        tableBody.innerHTML = '';
        if (data.length === 0) {
            tableBody.innerHTML = '<tr><td colspan="6" style="padding: 1rem; text-align: center;">Nenhum registro encontrado.</td></tr>';
            return;
        }

        data.forEach(item => {
            const tr = document.createElement('tr');
            tr.style.borderBottom = '1px solid rgba(255,255,255,0.05)';
            
            // Formatador simples de data
            const date = new Date(item.timestamp);
            const formattedDate = `${date.toLocaleDateString()} ${date.toLocaleTimeString([], {hour: '2-digit', minute:'2-digit'})}`;

            tr.innerHTML = `
                <td style="padding: 0.75rem;">#${item.id}</td>
                <td style="padding: 0.75rem; font-weight: 600;">${escapeHTML(item.paciente_nome)}</td>
                <td style="padding: 0.75rem; max-width: 200px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">${escapeHTML(item.sintomas_principais)}</td>
                <td style="padding: 0.75rem; max-width: 300px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis;">${escapeHTML(item.resumo_clinico)}</td>
                <td style="padding: 0.75rem;"><span style="padding: 0.2rem 0.6rem; border-radius: 12px; font-size: 0.75rem; font-weight: 600; background: rgba(167, 139, 250, 0.2); color: var(--accent-purple);">${item.status}</span></td>
                <td style="padding: 0.75rem; color: var(--text-muted);">${formattedDate}</td>
            `;
            tableBody.appendChild(tr);
        });
    }

    // Segurança básica contra XSS no render
    function escapeHTML(str) {
        if (!str) return '';
        return str.replace(/[&<>'"]/g, 
            tag => ({
                '&': '&amp;',
                '<': '&lt;',
                '>': '&gt;',
                "'": '&#39;',
                '"': '&quot;'
            }[tag] || tag)
        );
    }
});
