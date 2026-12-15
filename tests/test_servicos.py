
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

import database


class TestServicos(unittest.TestCase):

    def setUp(self):
        self.temp_dir = TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        db_path = Path(self.temp_dir.name) / "teste.db"

        self.db_patch = patch.object(database, "DB_PATH", db_path)
        self.db_patch.start()
        self.addCleanup(self.db_patch.stop)

        from app import app

        database.init_db()

        self.client = app.test_client()

    def cadastrar_servico(self):
        return self.client.post(
            "/servicos",
            data={
                "descricao": "Lavagem Completa",
                "preco": "80.00",
                "duracao": "120"
            },
            follow_redirects=True
        )

    def consultar_servicos(self):
        connection = database.get_connection()

        try:
            return connection.execute(
                "SELECT * FROM servicos ORDER BY id"
            ).fetchall()

        finally:
            connection.close()

    def test_pagina_inicial(self):
        resposta = self.client.get("/")

        self.assertEqual(resposta.status_code, 200)
        self.assertIn(
            "FlowDetail",
            resposta.get_data(as_text=True)
        )

    def test_listagem_vazia(self):
        resposta = self.client.get("/servicos")

        self.assertEqual(resposta.status_code, 200)
        self.assertIn(
            "Nenhum serviço cadastrado.",
            resposta.get_data(as_text=True)
        )

    def test_cadastro_servico(self):
        resposta = self.cadastrar_servico()
        registros = self.consultar_servicos()

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(registros), 1)
        self.assertEqual(registros[0]["descricao"], "Lavagem Completa")
        self.assertEqual(registros[0]["preco_centavos"], 8000)
        self.assertEqual(registros[0]["duracao_minutos"], 120)

        self.assertIn(
            "Serviço cadastrado com sucesso!",
            resposta.get_data(as_text=True)
        )

    def test_listagem_servicos(self):
        self.cadastrar_servico()

        resposta = self.client.get("/servicos")
        conteudo = resposta.get_data(as_text=True)

        self.assertEqual(resposta.status_code, 200)
        self.assertIn("Lavagem Completa", conteudo)
        self.assertIn("R$ 80,00", conteudo)
        self.assertIn("120 min", conteudo)

    def test_cadastro_invalido(self):
        casos = [
            {"descricao": "", "preco": "80", "duracao": "120"},
            {"descricao": "Lavagem", "preco": "-10", "duracao": "120"},
            {"descricao": "Lavagem", "preco": "abc", "duracao": "120"},
            {"descricao": "Lavagem", "preco": "10.999", "duracao": "120"},
            {"descricao": "Lavagem", "preco": "80", "duracao": "0"},
            {"descricao": "Lavagem", "preco": "80", "duracao": "-30"},
            {"descricao": "Lavagem", "preco": "80", "duracao": "1.5"},
            {"descricao": "A" * 151, "preco": "80", "duracao": "120"}
        ]

        for dados in casos:
            with self.subTest(dados=dados):
                resposta = self.client.post(
                    "/servicos",
                    data=dados
                )

                self.assertEqual(resposta.status_code, 400)

        self.assertEqual(len(self.consultar_servicos()), 0)

    def test_edicao_servico(self):
        self.cadastrar_servico()

        servico_id = self.consultar_servicos()[0]["id"]

        resposta = self.client.get(
            f"/servicos/{servico_id}/editar"
        )

        self.assertEqual(resposta.status_code, 200)

        resposta = self.client.post(
            f"/servicos/{servico_id}/editar",
            data={
                "descricao": "Lavagem Premium",
                "preco": "100.00",
                "duracao": "150"
            },
            follow_redirects=True
        )

        registros = self.consultar_servicos()

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(registros), 1)
        self.assertEqual(registros[0]["id"], servico_id)
        self.assertEqual(registros[0]["descricao"], "Lavagem Premium")
        self.assertEqual(registros[0]["preco_centavos"], 10000)
        self.assertEqual(registros[0]["duracao_minutos"], 150)

        self.assertIn(
            "Serviço atualizado com sucesso!",
            resposta.get_data(as_text=True)
        )

    def test_edicao_invalida(self):
        self.cadastrar_servico()

        servico_id = self.consultar_servicos()[0]["id"]

        resposta = self.client.post(
            f"/servicos/{servico_id}/editar",
            data={
                "descricao": "Lavagem Premium",
                "preco": "-100",
                "duracao": "150"
            }
        )

        self.assertEqual(resposta.status_code, 400)

        registro = self.consultar_servicos()[0]

        self.assertEqual(registro["descricao"], "Lavagem Completa")
        self.assertEqual(registro["preco_centavos"], 8000)

    def test_exclusao_servico(self):
        self.cadastrar_servico()

        servico_id = self.consultar_servicos()[0]["id"]

        resposta = self.client.post(
            f"/servicos/{servico_id}/excluir",
            follow_redirects=True
        )

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(self.consultar_servicos()), 0)

        self.assertIn(
            "Serviço excluído com sucesso!",
            resposta.get_data(as_text=True)
        )

    def test_exclusao_por_get(self):
        self.cadastrar_servico()

        servico_id = self.consultar_servicos()[0]["id"]

        resposta = self.client.get(
            f"/servicos/{servico_id}/excluir"
        )

        self.assertEqual(resposta.status_code, 405)
        self.assertEqual(len(self.consultar_servicos()), 1)

    def test_servico_inexistente(self):
        resposta = self.client.get("/servicos/999/editar")
        self.assertEqual(resposta.status_code, 404)

        resposta = self.client.post("/servicos/999/excluir")
        self.assertEqual(resposta.status_code, 404)

    def test_arquivos_estaticos(self):
        css = self.client.get("/static/css/style.css")
        javascript = self.client.get("/static/js/script.js")

        self.assertEqual(css.status_code, 200)
        self.assertEqual(javascript.status_code, 200)

        css.close()
        javascript.close()

    def test_vinculacao_javascript(self):
        resposta = self.client.get("/servicos")

        self.assertIn(
            "/static/js/script.js",
            resposta.get_data(as_text=True)
        )


if __name__ == "__main__":
    unittest.main()
