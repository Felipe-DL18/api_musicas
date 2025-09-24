from app.repositories.avaliacao_repository import AvaliacaoRepository
from app.config.logger import LoggingSingleton

class AvaliacaoService:
    def __init__(self, avaliacao_repository:AvaliacaoRepository):
        self.avaliacao_repo=avaliacao_repository
        self.logger= LoggingSingleton()

    def obter_todas_avaliacao(self):
        return self.avaliacao_repo.listar_avaliacao()
    
    def obter__avaliacao_por_id(self, avaliacao_id):
        return self.avaliacao_repo.buscar_avaliacao_por_id(avaliacao_id)
    
    def criar_nova_avaliacao(self, dados_avaliacao):
        if not dados_avaliacao.get("avaliacao"):
            self.logger.error("campo avaliação é obrigatorio")
            raise ValueError("avaliação é obrigatoria")
        self.logger.info("nova avaliação criada com sucesso")
        return self.avaliacao_repo.adicionar_avaliacao(dados_avaliacao)
    
    def atualizar_avaliacao_existente(self, avaliacao_id,dados_avaliacao):
        avaliacao= self.avaliacao_repo.buscar_avaliacao_por_id(avaliacao_id)
        if not avaliacao:
            self.logger.warning(f"falha na atualização, id avaliação inexistente: ID {avaliacao_id}")
            return None
        self.logger.info(f"atualização bem sucedida: ID {avaliacao_id}")
        return self.avaliacao_repo.atulizar_avaliacao(avaliacao_id,dados_avaliacao)
    
    def deletar_avaliacao_existente(self, avaliacao_id):
        sucesso= self.avaliacao_repo.deletar_avaliacao(avaliacao_id)
        if sucesso:
            self.logger.info(f"avaliação deletada com sucesso: ID {avaliacao_id}")
        else:
            self.logger.warning(f"Tentativa de deletar avaliaççã inexistente: ID {avaliacao_id}")

        return sucesso