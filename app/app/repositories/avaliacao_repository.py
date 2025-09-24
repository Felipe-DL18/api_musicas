from app.models.musica import Musica
from app.models.avaliacao import Avaliacao
from app.config.db_config import db

class AvaliacaoRepository:
    def listar_avaliacao(self):
        avaliacao=Avaliacao.query.all()
        return [avaliacao.to_dict() for avaliacao in avaliacao]
    
    def buscar_avaliacao_por_id(self,id):
        avaliacao=Avaliacao.query.get(id)
        return avaliacao.to_dict() if avaliacao else None

    def adicionar_avaliacao(self,dados_avaliacao):
        avaliac=Avaliacao(
            avaliacao=dados_avaliacao["avaliacao"]
        )

        db.session.add(avaliac)
        db.session.commit()
        return avaliac.to_dict()
    
    def atulizar_avaliacao(self,id,dados_avaliacao):
        avaliacao= Avaliacao.query.get(id)
        if avaliacao:
            avaliacao.avaliacao= dados_avaliacao.get("avaliacao", avaliacao.avaliacao)
            db.session.commit()
            return avaliacao.to_dict()
        return None
    
    def deletar_avaliacao(self,id):
        avaliacao= Avaliacao.query.get(id)
        if avaliacao:
            db.session.delete(avaliacao)
            db.session.commit()
            return True
        return False