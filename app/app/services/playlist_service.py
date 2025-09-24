from app.repositories.playlist import PlaylistRepoitory
from app.config.logger import LoggingSingleton

class PlaylistService:
    def __init__(self, playlist_repository: PlaylistRepoitory):
        self.playlist_repo= playlist_repository
        self.logger= LoggingSingleton()

    def obter_todas_playlists(self):
        return self.playlist_repo.listar_playlist()
    
    def obter_playlist_por_id(self, playlist_id):
        return self.playlist_repo.buscar_por_id(playlist_id)
    
    def criar_nova_playlist(self, dados_playlist):
        if not dados_playlist.get("nome"):
            self.logger.error("o nome é um campo obrigatorio")
            raise ValueError("nome é obrigatorio")
        self.logger.info("nova playlist foi criada com sucesso")
        return self.playlist_repo.adicionar_playlist(dados_playlist)
    
    def atualizar_playlist_existente(self, palylist_id, dados_playlist):
        playlist= self.playlist_repo.buscar_por_id(palylist_id)
        if not playlist:
            self.logger.warning(f"falha na atualização, id da playlist inexistente: ID {palylist_id}")
            return None
        self.logger.info(f"playlist atualizada: ID{palylist_id}")
        return self.playlist_repo.atualizar_playlist(dados_playlist)
    
    def deletar_playlist_existente(self, playlist_id):
        playlist= self.playlist_repo.deletar_playlist(playlist_id)
        if playlist:
            self.logger.info("playlist removida com sucesso")
        else:
            self.logger.warning("falha ao remover a playlist")
        return playlist
