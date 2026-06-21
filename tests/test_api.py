import unittest
import json
import os
import sqlite3
from app import app, DB_PATH, ADMIN_TOKEN

class TestAPI(unittest.TestCase):
    def setUp(self):
        # Set up a test database or clear existing for strict isolation
        # For simplicity in this suite, we'll just test the live endpoints on the test context
        self.app = app.test_client()
        self.app.testing = True

        # Limpar o banco de dados antes de cada teste
        if os.path.exists(DB_PATH):
            conn = sqlite3.connect(DB_PATH)
            cursor = conn.cursor()
            cursor.execute("DELETE FROM pre_consultas")
            cursor.execute("DELETE FROM pacientes")
            conn.commit()
            conn.close()

    def test_health_check(self):
        # Arrange & Act
        response = self.app.get('/api/health')
        data = json.loads(response.data)

        # Assert
        self.assertEqual(response.status_code, 200)
        self.assertEqual(data['status'], 'ok')

    def test_post_valido_pre_consulta(self):
        # Arrange
        payload = {
            "paciente_nome": "João da Silva",
            "paciente_data_nascimento": "1990-01-01",
            "paciente_telefone": "11999999999",
            "paciente_email": "joao@email.com",
            "sintomas_principais": "Dor de cabeça forte e febre.",
            "historico_medico": "Hipertensão",
            "medicamentos_em_uso": "Losartana",
            "alergias": "Dipirona"
        }

        # Act
        response = self.app.post('/api/pre-consulta',
                                 data=json.dumps(payload),
                                 content_type='application/json')
        data = json.loads(response.data)

        # Assert
        self.assertEqual(response.status_code, 201)
        self.assertIn("registrada com sucesso", data['message'])

    def test_post_invalido_sem_campo_obrigatorio(self):
        # Arrange
        payload = {
            "paciente_nome": "Maria José",
            # faltando paciente_data_nascimento
            "paciente_telefone": "11999999999",
            "paciente_email": "maria@email.com",
            "sintomas_principais": "Dor nas costas."
        }

        # Act
        response = self.app.post('/api/pre-consulta',
                                 data=json.dumps(payload),
                                 content_type='application/json')
        data = json.loads(response.data)

        # Assert
        self.assertEqual(response.status_code, 400)
        self.assertIn("error", data)

    def test_get_autorizado(self):
        # Arrange
        # Insert one record first
        payload = {
            "paciente_nome": "Teste Admin",
            "paciente_data_nascimento": "2000-01-01",
            "paciente_telefone": "11888888888",
            "paciente_email": "teste@teste.com",
            "sintomas_principais": "Teste unitario."
        }
        self.app.post('/api/pre-consulta', data=json.dumps(payload), content_type='application/json')

        # Act
        response = self.app.get('/api/pre-consultas', headers={'X-Admin-Token': ADMIN_TOKEN})
        data = json.loads(response.data)

        # Assert
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(data, list)
        self.assertEqual(len(data), 1)

    def test_get_sem_token_rejeitado(self):
        # Act
        response = self.app.get('/api/pre-consultas')
        
        # Assert
        self.assertEqual(response.status_code, 401)
        self.assertIn("error", json.loads(response.data))

if __name__ == '__main__':
    unittest.main()
