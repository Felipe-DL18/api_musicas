import unittest
from unittest.mock import MagicMock

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

from app.services.artista_service import ArtistaService
from app.models.artista import Artista

class TestArtistaService(unittest.TestCase):
    def setUp(self):
        self.mock_artista_repo=MagicMock()
        self.artista_service= ArtistaService(self.mock_artista_repo)

        self.artista_data={
            "id":1,
            "nome": "jefinho 99 uber",
            "nacionalidade":"Southe Korea do norte",
             "musicas_count": 255555
        }

    def test_obter_todas(self):
        self.mock_artista_repo.listar_artistas.return_value=[self.artista_data]

        artista=self.artista_service.obter_todas_artistas()

        self.assertEqual(len(artista),1)
        self.assertEqual(artista[0]["nome"], "jefinho 99 uber")
        self.mock_artista_repo.listar_artistas.assert_called_once()

    def test_criar_novo_artista_sucesso(self):
        self.mock_artista_repo.adicionar_artista.return_value = self.artista_data

        artista_criado= self.artista_service.criar_novo_artista(self.artista_data)

        self.assertIsNotNone(artista_criado)
        self.assertEqual(artista_criado["nome"], "jefinho 99 uber")
        self.mock_artista_repo.adicionar_artista.assert_called_once_with(self.artista_data)

    def test_criar_novo_artista_campos_obrigatorios_faltando(self):
        dados_invalidos={"nome":""}
        with self.assertRaises(ValueError) as cm:
            self.artista_service.criar_novo_artista(dados_invalidos)
        self.assertEqual(str(cm.exception),"o nome é obrigatorio")
        self.mock_artista_repo.adicionar_artista.assert_not_called()

if __name__=='__main__':
    unittest.main()