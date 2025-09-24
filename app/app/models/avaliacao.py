from app.config.db_config import db

class Avaliacao(db.Model):
    __tablename__="avaliacao"

    id=db.Column(db.Integer, primary_key=True)
    avaliacao=db.Column(db.Integer, nullable=False)
    musicas=db.relationship("Musica", backref="avaliacao", lazy=True)

    def to_dict(self):
        return {
        "id": self.id,
        "avaliacao": self.avaliacao,
        "quantidade_musicas": len(self.musicas)
    }
    def __repr__(self):
        return f"<avaliação {self.avaliacao}>"