import unittest
from unittest.mock import MagicMock

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

from app.services.avaliacao_service import AvaliacaoService

class TestAvaliacaoService(unittest.TestCase):
    def setUp(self):
        self.mock_avaliacao_repo=MagicMock()
        self.avaliacao_service= AvaliacaoService(self.mock_avaliacao_repo)

        self.avaliacao_data={
            "id":1,
            "avaliacao":4,
        }

    def test_obter_todas(self):
        self.mock_avaliacao_repo.listar_avaliacao.return_value = [self.avaliacao_data]

        avaliacao=self.avaliacao_service.obter_todas_avaliacao()

        self.assertEqual(len(avaliacao),1)
        self.assertEqual(avaliacao[0]["avaliacao"], 4)
        self.mock_avaliacao_repo.listar_avaliacao.assert_called_once()

    def test_criar_nova_avaliacao_sucesso(self):
        self.mock_avaliacao_repo.adicionar_avaliacao.return_value=self.avaliacao_data

        avaliacao_criada= self.avaliacao_service.criar_nova_avaliacao(self.avaliacao_data)

        self.assertIsNotNone(avaliacao_criada)
        self.assertEqual(avaliacao_criada["avaliacao"],4)
        self.mock_avaliacao_repo.adicionar_avaliacao.assert_called_once_with(self.avaliacao_data)

    def test_criar_nova_avaliacao_campos_obrigatorios_faltando(self):
        dados_invalidos={"avaliacao":None,}
        with self.assertRaises(ValueError) as cm:
            self.avaliacao_service.criar_nova_avaliacao(dados_invalidos)
        self.assertEqual(str(cm.exception), "avaliação é obrigatoria")
        self.mock_avaliacao_repo.adicionar_avaliacao.assert_not_called()

if __name__=='__main__':
    unittest.main()