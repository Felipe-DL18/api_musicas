from app.config.db_config import db

class Playlist(db.Model):
    __tablename__= 'playlist'

    id = db.Column(db.Integer, primary_key=True)
    nome= db.Column(db.String(20), nullable=False)
    descricao= db.Column(db.String(100), nullable=False)
    musicas = db.relationship("Musica", backref="playlist", lazy=True)

    def to_dict(self):
        return{
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "quantidade_musicas": len(self.musicas),
            "musicas": [m.id for m in self.musicas]
        }
    
    def __repr__(self):
        return f"<musicas: {self.musicas}>"