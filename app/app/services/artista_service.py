from app.config.logger import LoggingSingleton
from app.repositories.artista_repository import ArtistaRepository

class ArtistaService:
    def __init__(self,artista_repository:ArtistaRepository): 
        self.artista_repo= artista_repository 
        self.logger= LoggingSingleton() 

    def obter_todas_artistas(self): 
        return self.artista_repo.listar_artistas() 

    def obter__artista_por_id(self, artista_id): 
        return self.artista_repo.buscar_artista_por_id(artista_id)
     
    def criar_novo_artista(self, dados_artista): 
        if not dados_artista.get("nome"): 
            msg = "Falha ao criar artista: nome é obrigatório" 
            self.logger.error(msg) 
            raise ValueError("o nome é obrigatorio") 
        msg = f"Artista criado: {dados_artista['nome']} (ID: {dados_artista.get('id')})" 
        self.logger.info(msg) 
        return self.artista_repo.adicionar_artista(dados_artista) 
    
    def atualizar_artista_existente(self, artista_id,dados_artista): 
        artista= self.artista_repo.buscar_artista_por_id(artista_id) 
        if not artista: 
            msg = f"Tentativa de atualizar artista inexistente: ID {artista_id}" 
            self.logger.warning(msg) 
            return None
        msg = f"Artista atualizado: ID {artista_id}" 
        self.logger.info(msg) 
        return self.artista_repo.atualizar_artista(artista_id,dados_artista) 
    
    def deletar_artista_existente(self,artista_id): 
        sucesso=self.artista_repo.deletar_artista(artista_id) 
        if sucesso: 
            msg = f"Artista deletado: ID {artista_id}" 
            self.logger.info(msg) 

        else: 
            msg = f"Tentativa de deletar artista inexistente: ID {artista_id}" 
            self.logger.warning(msg) 
        return sucesso