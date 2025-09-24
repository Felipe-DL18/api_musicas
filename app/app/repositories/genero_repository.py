from app.models.genero import Genero
from app.config.db_config import db

class GeneroRepository:
    def listar(self):
        generos=Genero.query.all()
        return[genero.to_dict() for genero in generos]
    
    def buscar_id(self,id):
        genero=Genero.query.get(id)
        return genero.to_dict() if genero else None
    
    def adicionar_genero(self,dados_genero):
        genero=Genero(
            nome=dados_genero["nome"],
            publico_alvo=dados_genero["publico_alvo"],
        )
        db.session.add(genero)
        db.session.commit()
        return genero.to_dict()
    
    def atualizar_genero(self,id,dados_genero):
        genero=Genero.query.get(id)
        if genero:
            genero.nome=dados_genero.get("nome",genero.nome)
            genero.publico_alvo=dados_genero.get("publico_alvo",genero.nome)
            db.session.commit()
            return genero.to_dict()
        return None
    
    def deletar_genero(self,id):
        genero=Genero.query.get(id)
        if genero:
            db.session.delete(genero)
            db.session.commit()
            return True
        return False