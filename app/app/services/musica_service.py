from app.repositories.musica_repository import MusicaRepository
from app.config.logger import LoggingSingleton

class MusicaService:
    def __init__(self,musica_repository:MusicaRepository):
        self.musica_repo= musica_repository
        self.logger= LoggingSingleton()

    def obter_todas_musicas(self, titulo=None,artista_nome=None,genero=None,ano=None):
        return self.musica_repo.listar(titulo=titulo, artista_nome=artista_nome,genero=genero,ano=ano)
    
    def obter_musica_por_id(self, musica_id):
        return self.musica_repo.buscar_por_id(musica_id)
    
    def criar_nova_musica(self, dados_musica):
        if not dados_musica.get("titulo") or not dados_musica.get("artista_nome"):
            self.logger.error("Erro ao criar nov musica, campos titulo e nome do artista são obrigatorios")
            raise ValueError("Titulo e nome do artista são obrigatorios")
        self.logger.info(f"sucesso ao criar nova musica: ID {dados_musica}")
        return self.musica_repo.adicionar_musica(dados_musica)
    
    def atualizar_musica_existente(self, musica_id,dados_musica):
        musica= self.musica_repo.buscar_por_id(musica_id)
        if not musica:
            self.logger.warning(f"error ao atualizar musica, musica inexisente: ID {dados_musica}")
            return None
        self.logger.info(f" musica criada com sucesso: ID {dados_musica}")
        return self.musica_repo.atualizar_musica(musica_id,dados_musica)
    
    def deletar_musica_existente(self,musica_id):
        sucesso=self.musica_repo.deletar_musica(musica_id)
        if sucesso:
            self.logger.info(f"musica deletada com sucesso: ID {musica_id}")
        else:
            self.logger.warning(f"erro, tentativa de deletar musica inexistente: ID {musica_id}")
        return sucesso