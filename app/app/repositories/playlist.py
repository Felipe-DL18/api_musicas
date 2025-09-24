from app.models.playlist import Playlist
from app.config.db_config import db
from app.models.musica import Musica

class PlaylistRepoitory:
    def listar_playlist(self):
        playlist= Playlist.query.all()
        return [pl.to_dict() for pl in playlist]
    
    def buscar_por_id(self, id):
        playlist= Playlist.query.get(id)
        return playlist.to_dict() if playlist else None
    
    def adicionar_playlist(self, dados_playlist):
        playlist= Playlist(
            nome=dados_playlist["nome"],
            descricao=dados_playlist["descricao"],
        )

        if "musicas" in dados_playlist and dados_playlist["musicas"]:
            musicas=Musica.query.filter(Musica.id.in_(dados_playlist["musicas"])).all()
            playlist.musicas.extend(musicas)

        db.session.add(playlist)
        db.session.commit()
        return playlist.to_dict()
    
    def atualizar_playlist(self,id, dados_playlist):
        playlist= Playlist.query.get(id)
        if playlist:
            playlist.nome= dados_playlist.get("nome", dados_playlist.nome)
            playlist.descricao=dados_playlist.get("descricao", dados_playlist.desricao)
            db.session.commit()
            return playlist.to_dict()
        return None
    
    def deletar_playlist(self, id):
        playlist= Playlist.query.get(id)
        if playlist:
            db.session.delete(playlist)
            db.session.commit()
            return True
        return False