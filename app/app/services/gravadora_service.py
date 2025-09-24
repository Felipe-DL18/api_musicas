from app.repositories.gravadora_repository import GravadoraRepository
from app.config.logger import LoggingSingleton

class GravadoraService:
    def __init__(self, gravadora_repositopry: GravadoraRepository):
        self.gravadora_repo= gravadora_repositopry
        self.logger= LoggingSingleton()

    def obter_todas_gravadoras(self):
        return self.gravadora_repo.listar_gravadoras()
    
    def obter_gravadora_por_id(self, gravadora_id):
        return self.gravadora_repo.buscar_gravadora_por_id(gravadora_id)
    
    def criar_nova_grvadora(self, dados_gavadora):
        if not dados_gavadora.get("nome"):
            self.logger.error("o nome é um campo obrigatorio")
            raise ValueError("nome é obrigatorio")
        self.logger.info("gravadora criada com sucesso")
        return self.gravadora_repo.adicionar_gravadora(dados_gavadora)
    
    def atualizar_gravadora_exsitente(self, gravadora_id, dados_gravadora):
        gravadora= self.gravadora_repo.buscar_gravadora_por_id(gravadora_id)
        if not gravadora:
            self.logger.warning(f"falha ao atalizar gravadora")
            return None
        self.logger.info(f"gravadora atualizada com sucesso")
        return self.gravadora_repo.atualizar_gravadora(gravadora_id,dados_gravadora)
    
    def deletar_gravadora_existente(self, gravadora_id):
        gravadora= self.gravadora_repo.deletar_gravadora(gravadora_id)
        if gravadora:
            self.logger.info("gravadora deletada com sucesso")
        else:
            self.logger.warning("falha ao deletar gravadora")
        return gravadora
    
    def buscar_musica_por_gavadora(self, gravadora):
        return self.gravadora_repo.obter_musicas_por_gravadora(gravadora)