import unittest
from unittest.mock import MagicMock

import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

from app.services.musica_service import MusicaService
from app.models.musica import Musica

class TestMusicaService(unittest.TestCase):
    def setUp(self):
        self.mock_musica_repo=MagicMock()
        self.musica_service = MusicaService(self.mock_musica_repo)

        self.musica_data={
            "id":1,
            "titulo":"Test Song",
            "artista_nome":"Test Artist",
            "genero":"pop",
            "ano":2020,
            "duracao":200,
        }
    
    def test_obter_todas(self):
        self.mock_musica_repo.listar.return_value = [self.musica_data]

        musicas=self.musica_service.obter_todas_musicas()

        self.assertEqual(len(musicas),1)
        self.assertEqual(musicas[0]["titulo"], "Test Song")
        self.mock_musica_repo.listar.assert_called_once()

    def test_criar_nova_musica_sucesso(self):
        self.mock_musica_repo.adicionar_musica.return_value=self.musica_data

        musica_criada= self.musica_service.criar_nova_musica(self.musica_data)

        self.assertIsNotNone(musica_criada)
        self.assertEqual(musica_criada["titulo"],"Test Song")
        self.mock_musica_repo.adicionar_musica.assert_called_once_with(self.musica_data)

    def test_criar_nova_musica_campos_obrigatorios_faltando(self):
        dados_invalidos={"titulo":"","artista_nome":"Artista"}
        with self.assertRaises(ValueError) as cm:
            self.musica_service.criar_nova_musica(dados_invalidos)
        self.assertEqual(str(cm.exception), "Titulo e nome do artista são obrigatorios")
        self.mock_musica_repo.adicionar_musica.assert_not_called()

if __name__=='__main__':
    unittest.main()
