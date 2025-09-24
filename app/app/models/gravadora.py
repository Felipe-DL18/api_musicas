from app.config.db_config import db

class Gravadora(db.Model):
    _tablenam__="gravadora"

    id=db.Column(db.Integer, primary_key=True)
    nome=db.Column(db.String(100), nullable=False)
    diretor=db.Column(db.String(100), nullable=False)
    nacionalidade=db.Column(db.String(100), nullable=False)
    ano_criacao=db.Column(db.Integer, nullable=False)
    musicas=db.relationship('Musica', backref='gravadora', lazy=True)

    def to_dict(self):
        return{
            "id":self.id,
            "nome":self.nome,
            "diretor":self.diretor,
            "nacionalidade":self.nacionalidade,
            "ano_criacao": self.ano_criacao,
            "musicas":[m.id for m in self.musicas]
        }
    
    def __repr__(self):
        return f"<gravadora {self.nome}"