import unittest
from unittest.mock import MagicMock
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

from app.services.playlist_service import PlaylistService

class TestPlaylistService(unittest.TestCase):
    def setUp(self):
        self.mock_playlist_repo = MagicMock()
        self.playlist_service = PlaylistService(self.mock_playlist_repo)

        self.playlist_data = {
            "id": 1,
            "nome": "teste",
            "descricao": "é isso ai",
        }

    def test_obter_todas(self):

        self.mock_playlist_repo.listar_playlist.return_value = [self.playlist_data]

        playlists = self.playlist_service.obter_todas_playlists()

        self.assertEqual(len(playlists), 1)
        self.assertEqual(playlists[0]["nome"], "teste")
        self.mock_playlist_repo.listar_playlist.assert_called_once()

    def test_criar_nova_playlist_sucesso(self):
        self.mock_playlist_repo.adicionar_playlist.return_value = self.playlist_data

        playlist_criada = self.playlist_service.criar_nova_playlist(self.playlist_data)

        self.assertIsNotNone(playlist_criada)
        self.assertEqual(playlist_criada["nome"], "teste")
        self.mock_playlist_repo.adicionar_playlist.assert_called_once_with(self.playlist_data)

    def test_criar_nova_playlist_campos_obrigatorios_faltando(self):
        dados_invalidos = {"nome": None}
        with self.assertRaises(ValueError) as cm:
            self.playlist_service.criar_nova_playlist(dados_invalidos)
        self.assertEqual(str(cm.exception), "nome é obrigatorio")
        self.mock_playlist_repo.adicionar_playlist.assert_not_called()


if __name__ == '__main__':
    unittest.main()
