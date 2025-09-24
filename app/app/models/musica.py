from app.config.db_config import db

class Musica(db.Model):
    __tablename__=  'musicas'
        
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    artista_nome = db.Column(db.String(100), db.ForeignKey('artistas.nome'))
    genero= db.Column(db.String(100),)
    ano = db.Column(db.Integer)
    duracao = db.Column(db.Integer)
    link_youtube= db.Column(db.String(100))
    avaliacao_id= db.Column(db.Integer, db.ForeignKey('avaliacao.id'))
    playlist_id= db.Column(db.Integer, db.ForeignKey('playlist.id'))
    id_gravadora=db.Column(db.Integer, db.ForeignKey('gravadora.id'))
    
    def to_dict(self):
        data={
            "id": self.id,
            "titulo": self.titulo,
            "ano": self.ano,
            "duracao": self.duracao,
            "link youtube":self.link_youtube,
            "genero":self.genero,
            "artista_id": self.artista.id if self.artista else None,
            "artista_nome": self.artista.nome if self.artista else None,
            "avaliação":self.avaliacao.avaliacao if self.avaliacao else None,
}
        return data

    def __rrp__(self):
        return f"<Musica {self.titulo} by {self.artista_nome}>"
    
