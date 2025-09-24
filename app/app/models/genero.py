from app.config.db_config import db

class Genero(db.Model):
    __tablename__ = 'genero'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False, unique=True)
    publico_alvo=db.Column(db.String(100), nullable=False, unique=False)
    #musicas = db.relationship('Musica', backref='genero', lazy=True)

    
    def to_dict(self):
        return{
            "id": self.id,
            "nome":self.nome,
            "publico alvo":self.publico_alvo,
        }

    def __rrp__(self):
        return f" genero:{self.nome}, publico alvo:{self.publico_alvo})"