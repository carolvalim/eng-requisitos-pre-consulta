import os
import sqlite3
import csv
import io
from flask import Flask, request, jsonify, Response
from datetime import datetime

app = Flask(__name__, static_folder='static')

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, 'database.db')
ADMIN_TOKEN = "admin-vem-2026"

def get_db_connection():
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn
    except sqlite3.Error as e:
        print(f"❌ Falha crítica ao conectar no banco: {e}")
        return None

def init_db():
    print("💾 Verificando e inicializando banco de dados...")
    conn = get_db_connection()
    if not conn:
        print("⚠️ Falha recuperada automaticamente: Não foi possível criar banco. Permissões de pasta?")
        return
        
    try:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS pacientes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_nome TEXT NOT NULL,
                paciente_data_nascimento DATE NOT NULL,
                paciente_telefone TEXT NOT NULL,
                paciente_email TEXT NOT NULL,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS pre_consultas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                paciente_id INTEGER NOT NULL,
                sintomas_principais TEXT NOT NULL,
                historico_medico TEXT,
                medicamentos_em_uso TEXT,
                alergias TEXT,
                resumo_clinico TEXT NOT NULL,
                status TEXT DEFAULT 'PENDENTE',
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (paciente_id) REFERENCES pacientes (id)
            )
        ''')
        conn.commit()
        print("✅ Banco inicializado com sucesso.")
    except Exception as e:
        print(f"❌ Erro ao criar tabelas: {e}")
    finally:
        conn.close()

# Inicialização resiliente
init_db()

@app.route('/')
def index():
    return app.send_static_file('index.html')

@app.route('/admin')
def admin():
    return app.send_static_file('admin.html')

@app.route('/<path:path>')
def serve_static(path):
    return app.send_static_file(path)

@app.route('/api/health', methods=['GET'])
def health_check():
    # Verifica a saúde real do banco de dados
    conn = get_db_connection()
    if conn:
        conn.close()
        return jsonify({"status": "ok"}), 200
    return jsonify({"status": "error", "message": "Banco de dados indisponível"}), 503

@app.route('/api/pre-consulta', methods=['POST'])
def create_pre_consulta():
    if not request.is_json:
        return jsonify({"error": "Payload deve ser JSON"}), 400
        
    data = request.json
    print("📥 Nova pré-consulta recebida...")
    
    required_fields = ['paciente_nome', 'paciente_data_nascimento', 'paciente_telefone', 'paciente_email', 'sintomas_principais']
    for field in required_fields:
        val = data.get(field)
        if not val or str(val).strip() == '':
            print(f"❌ Erro de validação: formulário com campo '{field}' ausente/vazio.")
            return jsonify({"error": f"Campo obrigatório ausente: {field}"}), 400

    historico = data.get('historico_medico', '')
    medicamentos = data.get('medicamentos_em_uso', '')
    alergias = data.get('alergias', '')
    
    # Resumo Clínico (LGPD/Medical Rule: Sem diagnósticos)
    resumo_parts = [f"Paciente relata: {data['sintomas_principais']}."]
    if historico:
        resumo_parts.append(f"Histórico: {historico}.")
    if medicamentos:
        resumo_parts.append(f"Uso de medicamentos: {medicamentos}.")
    if alergias:
        resumo_parts.append(f"Alergias relatadas: {alergias}.")
    else:
        resumo_parts.append("Nenhuma alergia relatada.")
        
    resumo_clinico = " ".join(resumo_parts)

    try:
        conn = get_db_connection()
        if not conn:
            raise Exception("Banco de dados indisponível.")
            
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO pacientes (paciente_nome, paciente_data_nascimento, paciente_telefone, paciente_email)
            VALUES (?, ?, ?, ?)
        ''', (data['paciente_nome'], data['paciente_data_nascimento'], data['paciente_telefone'], data['paciente_email']))
        
        paciente_id = cursor.lastrowid
        
        cursor.execute('''
            INSERT INTO pre_consultas (paciente_id, sintomas_principais, historico_medico, medicamentos_em_uso, alergias, resumo_clinico)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (paciente_id, data['sintomas_principais'], historico, medicamentos, alergias, resumo_clinico))
        
        conn.commit()
        conn.close()
        
        print("✅ Registro salvo no SQLite com sucesso.")
        return jsonify({"message": "Pré-consulta registrada com sucesso"}), 201
    except Exception as e:
        print(f"❌ Erro interno ao salvar registro: {str(e)}")
        # Tenta re-inicializar o banco se estiver corrompido ou deletado
        init_db()
        return jsonify({"error": "Erro interno no servidor ao persistir dados."}), 500

@app.route('/api/pre-consultas', methods=['GET'])
def get_pre_consultas():
    token = request.headers.get('X-Admin-Token')
    if not token or token != ADMIN_TOKEN:
        print("❌ Tentativa de acesso administrativo sem token válido.")
        return jsonify({"error": "Não autorizado"}), 401
        
    print("📊 Consulta administrativa executada.")
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT p.id, pa.paciente_nome, p.sintomas_principais, p.resumo_clinico, p.status, p.timestamp
            FROM pre_consultas p
            JOIN pacientes pa ON p.paciente_id = pa.id
            ORDER BY p.timestamp DESC
        ''')
        rows = cursor.fetchall()
        conn.close()
        
        result = [dict(row) for row in rows]
        return jsonify(result), 200
    except Exception as e:
        print(f"❌ Erro ao buscar pre-consultas: {e}")
        return jsonify({"error": "Erro no servidor"}), 500

@app.route('/api/exportar-csv', methods=['GET'])
def export_csv():
    token = request.headers.get('X-Admin-Token')
    if not token or token != ADMIN_TOKEN:
        print("❌ Tentativa de exportação sem token válido.")
        return jsonify({"error": "Não autorizado"}), 401
        
    print("📊 Exportação CSV solicitada.")
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT p.id, pa.paciente_nome, pa.paciente_telefone, pa.paciente_email, 
                   p.sintomas_principais, p.historico_medico, p.medicamentos_em_uso, 
                   p.alergias, p.resumo_clinico, p.status, p.timestamp
            FROM pre_consultas p
            JOIN pacientes pa ON p.paciente_id = pa.id
            ORDER BY p.timestamp DESC
        ''')
        rows = cursor.fetchall()
        conn.close()

        si = io.StringIO()
        # UTF-8 BOM for Excel compatibility
        si.write('\ufeff')
        
        writer = csv.writer(si, delimiter=';')
        # Cabeçalhos
        writer.writerow(['ID', 'Paciente', 'Telefone', 'Email', 'Sintomas', 'Histórico', 'Medicamentos', 'Alergias', 'Resumo Clínico', 'Status', 'Data/Hora'])
        
        for r in rows:
            writer.writerow([
                r['id'], r['paciente_nome'], r['paciente_telefone'], r['paciente_email'],
                r['sintomas_principais'], r['historico_medico'], r['medicamentos_em_uso'],
                r['alergias'], r['resumo_clinico'], r['status'], r['timestamp']
            ])

        output = si.getvalue()
        return Response(
            output,
            mimetype="text/csv",
            headers={"Content-disposition": "attachment; filename=pre_consultas_export.csv"}
        )
    except Exception as e:
        print(f"❌ Erro na exportação CSV: {e}")
        return jsonify({"error": "Erro ao gerar exportação"}), 500

if __name__ == '__main__':
    # Garante permissões iniciais e modo de falha contornada
    app.run(host='0.0.0.0', port=5000, debug=True)
