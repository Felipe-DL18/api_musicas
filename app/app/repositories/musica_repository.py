from app.models.musica import Musica
from app.models.artista import Artista
from app.models.avaliacao import Avaliacao
from app.config.db_config import db
from sqlalchemy import and_

class MusicaRepository:
    def listar(self, titulo=None, artista_nome=None,genero=None,ano=None):
        query=Musica.query
        
        if titulo:
            query=query.filter(Musica.titulo.ilike(f"%{titulo}%"))
        if artista_nome:
            query=query.filter(Musica.artista_nome.ilike(f"%{artista_nome}%"))
        if genero:
            query=query.filter(Musica.genero.ilike(f"%{genero}%"))
        if ano:
            query=query.filter(Musica.ano.ilike(f"%{ano}%"))

        musicas=query.order_by(Musica.titulo).all()
        return[musica.to_dict() for musica in musicas]
    
    def buscar_por_id(self,id):
        musica=Musica.query.get(id)
        return musica.to_dict() if musica else None
    
    def adicionar_musica(self,dados_musica):
       artista_nome=dados_musica["artista_nome"]
       avaliacao_n=dados_musica["avaliacao"]

       artista=Artista.query.filter_by(nome=artista_nome).first()
       avaliacao=Avaliacao.query.filter_by(avaliacao=avaliacao_n).first()
       if not artista:
           avaliacao=Avaliacao(avali=avaliacao_n)
           artista=Artista(nome=artista_nome)
           db.session.add(artista)
           db.session.commit()
       
       musica = Musica(
        titulo=dados_musica["titulo"],
        artista=artista,
        genero=dados_musica["genero"],
        ano=dados_musica.get("ano"),
        duracao=dados_musica.get("duracao"),
        link_youtube=dados_musica.get("link_youtube"),
        avaliacao=avaliacao
        )
       db.session.add(musica)
       db.session.commit()
       return musica.to_dict()
    
    def atualizar_musica(self,id,dados_musica):
        musica=Musica.query.get(id)
        if musica:
            musica.titulo=dados_musica.get("titulo",musica.titulo)
            musica.artista=dados_musica.get("artista",musica.artista)
            musica.genero=dados_musica.get("genero",musica.genero)
            musica.ano=dados_musica.get("ano",musica.ano)
            musica.duracao=dados_musica.get("duracao",musica.duracao)
            musica.link=dados_musica.get("link_youtube",musica.link_youtube)

            db.session.commit()
            return musica.to_dict()
        return None
        
    def deletar_musica(self,id):
        musica=Musica.query.get(id)
        if musica:
            db.session.delete(musica)
            db.session.commit()
            return True
        return False