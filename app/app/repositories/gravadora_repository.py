from app.models.gravadora import Gravadora
from app.models.musica import Musica
from app.config.db_config import db

class GravadoraRepository:
    def listar_gravadoras(self):
        gravadoras= Gravadora.query.all()
        return [gravadora.to_dict() for gravadora in gravadoras]
    
    def buscar_gravadora_por_id(self, id):
        gravadora= Gravadora.query.get(id)
        return gravadora.to_dict() if gravadora else None
    
    def adicionar_gravadora(self, dados_gravadora):
        gravadora= Gravadora(
            nome= dados_gravadora["nome"],
            diretor= dados_gravadora["diretor"],
            nacionalidade=dados_gravadora.get("nacionalidade"),
            ano_criacao=dados_gravadora.get("ano_criacao")
        )

        if "musicas" in dados_gravadora and dados_gravadora["musicas"]:
            musicas= Musica.query.filter(Musica.id.in_(dados_gravadora["musicas"])).all()
            gravadora.musicas.extend(musicas)

        db.session.add(gravadora)
        db.session.commit()
        return gravadora.to_dict()
    
    def atualizar_gravadora(self, id, dados_gravadora):
        gravadora= Gravadora.query.get(id)
        if gravadora:
            gravadora.nome = dados_gravadora.get("nome", gravadora.nome)
            gravadora.diretor = dados_gravadora.get("diretor", gravadora.diretor)
            gravadora.nacionalidade=dados_gravadora.get("nacionalidade", gravadora.nacionalidade)
            gravadora.ano_criacao= dados_gravadora.get("ano_criacao", gravadora.ano_criacao)
            db.session.commit()
            return gravadora.to_dict()
        return None
    
    def deletar_gravadora(self,id):
        gravadora= Gravadora.query.get(id)
        if gravadora:
            db.session.delete(gravadora)
            db.session.commit()
            return True
        return False
    
    def obter_musicas_por_gravadora(self,nome_gravadora):
        gravadora = Gravadora.query.filter_by(nome=nome_gravadora).first()
        if gravadora:
            return [musica.to_dict() for musica in gravadora.musicas]
        return []