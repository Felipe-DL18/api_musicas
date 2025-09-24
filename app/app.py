from flask import Flask, jsonify, request
from app.config.db_config import db_manager
from app.models.musica import Musica
from app.repositories.musica_repository import MusicaRepository
from app.repositories.artista_repository import ArtistaRepository
from app.services.musica_service import MusicaService
from app.services.artista_service import ArtistaService
from app.services.avaliacao_service import AvaliacaoService
from app.repositories.avaliacao_repository import AvaliacaoRepository
from app.repositories.playlist import PlaylistRepoitory
from app.services.playlist_service import PlaylistService
from app.services.gravadora_service import GravadoraService
from app.repositories.gravadora_repository import GravadoraRepository

app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///music.db"
app.config["SQLALCHEMY_TRACK_MODIFICATION"]=False
db_manager.init_app(app)

musica_repo=MusicaRepository()
musica_service= MusicaService(musica_repo)

artista_reposotory=ArtistaRepository()
artista_service=ArtistaService(artista_reposotory)

avaliacao_repository= AvaliacaoRepository()
avaliacao_service=AvaliacaoService(avaliacao_repository)

playlist_repository= PlaylistRepoitory()
playlist_service= PlaylistService(playlist_repository)

gravadora_reository= GravadoraRepository()
gravadora_service= GravadoraService(gravadora_reository)

@app.route("/musicas", methods=["GET"])
def get_musicas():
    titulo=request.args.get("titulo")
    artista_nome= request.args.get("artista_nome")
    genero=request.args.get("genero")
    ano=request.args.get("ano",type=int)

    musicas=musica_service.obter_todas_musicas(
        titulo=titulo,
        artista_nome=artista_nome,
        genero=genero,
        ano=ano
    )
    return jsonify(musicas)

@app.route("/buscar", methods=["GET"])
def get_buscar():
    id=4
    buscar=musica_service.obter_musica_por_id(id)
    if not buscar:
        return jsonify({"message": "Música não encontrada"}),404
    else:
        return buscar
    
@app.route('/musica', methods=['POST'])
def create_musica():

    dados=request.json
    if not dados:
        return jsonify({"message":"dados invalidos"}),400
    
    required_fields = ["titulo", "artista_nome", "genero", "ano", "duracao", "link_youtube"]

    if not all(field in dados for field in required_fields):
        return jsonify({"message":"Campos obrigatorios faltando"}),400
    if not dados["titulo"].strip() or not dados["artista_nome"].strip():
        return jsonify({"message": "Titulo e artista não podem ser vazios"}), 400
    
    try:
        musica_criada=musica_service.criar_nova_musica(dados)
        return jsonify(musica_criada),201
    except Exception as e:
        db_manager.session.rollback()
        print(f"Erros aocriar musica:{e}")
        return jsonify({"message": "Erro interno ao criar música"}), 500

@app.route("/musicas/<int:id>", methods=["PUT"])
def update_musica(id):
    dados=request.json
    if not dados:
        return jsonify({"message":"Dados invalidos"}),400
    
    try:
        musica_atualizada=musica_service.atualizar_musica_existente(id,dados)
        if musica_atualizada:
            return jsonify(musica_atualizada)
        return jsonify({"message":"musica não encontrada"}),404
    except Exception as e:
        db_manager.session.rollback()
        print(f"erros ao atualizar musica{e}")
        return jsonify({"message": "Erro interno ao atualizar música"}), 500

@app.route("/musicas/<int:id>",methods=["DELETE"])
def delete_musica(id):
    try:
        if musica_service.deletar_musica_existente(id):
            return jsonify({"message": "Música deletada com sucesso"}), 200
        return jsonify({"message": "Música não encontrada"}), 404
    except Exception as e:
        db_manager.session.rollback()
        print(f"Erro ao deletar música: {e}")
        return jsonify({"message": "Erro interno ao deletar música"}), 500

#---------------------------------------------------------------------------    
@app.route("/artistas", methods=["GET"])
def listar_artistas():
    artistas = artista_service.obter_todas_artistas()
    return jsonify(artistas)

@app.route("/artistas/<int:id>", methods=["GET"])
def buscar_artista(id):
    artista = artista_service.obter__artista_por_id(id)
    if not artista:
        return jsonify({"message": "Artista não encontrado"}), 404
    return jsonify(artista)

@app.route("/artistas", methods=["POST"])
def adicionar_artista():
    dados = request.json
    if not dados:
        return jsonify({"message": "Dados inválidos"}), 400

    required = ["nome"]
    if not all(campo in dados for campo in required):
        return jsonify({"message": "Campos obrigatórios faltando"}), 400

    artista_criado = artista_service.criar_novo_artista(dados)
    return jsonify(artista_criado), 201

@app.route("/artistas/<int:id>", methods=["PUT"])
def atualizar_artista(id):
    dados = request.json
    if not dados:
        return jsonify({"message": "Dados inválidos"}), 400

    artista_atualizado = artista_service.atualizar_artista_existente(id, dados)
    if artista_atualizado:
        return jsonify(artista_atualizado)
    return jsonify({"message": "Artista não encontrado"}), 404

@app.route("/artistas/<int:id>", methods=["DELETE"])
def deletar_artista(id):
    if artista_service.deletar_artista_existente(id):
        return jsonify({"message": "Artista deletado com sucesso"}), 200
    return jsonify({"message": "Artista não encontrado"}), 404


#---------------------------------------------------------------------------------------

@app.route("/avaliacao", methods=["GET"])
def listar_avaliacao():
    avaliacao= avaliacao_service.obter_todas_avaliacao()
    return jsonify(avaliacao)

@app.route("/avaliacao/<int:id>", methods=["GET"])
def buscar_avaliacao(id):
    avaliacao= avaliacao_service.obter__avaliacao_por_id(id)
    if not avaliacao:
        return jsonify({"message": "Avaliação não encontrado"}), 404
    return jsonify(avaliacao)

@app.route("/avaliacao", methods=["POST"])
def adicionar_avaliacao():
    dados=request.json
    if not dados:
        return jsonify({"message": "Dados inválidos"}), 400

    required=["avaliacao"]
    if not all(campo in dados for campo in required):
        return jsonify({"message": "Campos obrigatórios faltando"}), 400

    avaliacao_criada= avaliacao_service.criar_nova_avaliacao(dados)
    return jsonify(avaliacao_criada),201

@app.route("/avaliacao/<int:id>", methods=["PUT"])
def atualizar_avaliacao(id):
    dados= request.json
    if not dados:
        return jsonify({"message": "Dados inválidos"}), 400
    
    avaliacao_atualizada= avaliacao_service.atualizar_avaliacao_existente(id,dados)
    if avaliacao_atualizada:
        return jsonify(avaliacao_atualizada)
    return jsonify({"message": "Avaliação não encontrado"}), 404

@app.route("/avaliacao/<int:id>", methods=["DELETE"])
def deletar_avaliacao(id):
    if avaliacao_service.deletar_avaliacao_existente(id):
        return jsonify({"message": "Avaliação deletado com sucesso"}), 200
    return jsonify({"message": "Avaliação não encontrado"}), 404

#-------------------------------------------------------------

@app.route("/playlist", methods=['GET'])
def get_playlist():
    playlist = playlist_service.obter_todas_playlists()
    return jsonify(playlist)

@app.route("/playlist/<int:id>", methods=["GET"])
def buscar_playlist(id):
    playlist= playlist_service.obter_playlist_por_id(id)
    if not playlist:
        return jsonify({"message": "playlist não encontrado"}), 404
    return jsonify(playlist)

@app.route("/playlist", methods=["POST"])
def adicionar_playlist():
    dados=request.json
    if not dados:
        return jsonify({"message": "Dados inválidos"}), 400

    required=["nome", "descricao"]
    if not all(campo in dados for campo in required):
         return jsonify({"message": "Campos obrigatórios faltando"}), 400

    playlist_crida=playlist_service.criar_nova_playlist(dados)
    return jsonify(playlist_crida),200

@app.route("/playlist/int:id>", methods=["PUT"])
def atualizar_playlist(id):
    dados=request.json
    if not dados:
        return jsonify({"message": "Dados inválidos"}), 400
    
    playlist_atualizada= playlist_service.atualizar_playlist_existente(id,dados)
    if playlist_atualizada:
        return jsonify(playlist_atualizada)
    return jsonify({"message": "Playlist não encontrado"}), 404

@app.route("/playlist/<int:id>", methods=["DELETE"])
def deletar_playlist(id):
    if playlist_service.deletar_playlist_existente(id):
        return jsonify({"message": "Playlist deletada com sucesso"}), 200
    return jsonify({"message": "Playlist não encontrado"}), 404


#---------------------------------------------------------------
@app.route("/gravadora", methods=["GET"])
def listar_gravadoras():
    gravadora= gravadora_service.obter_todas_gravadoras()
    return jsonify(gravadora)

@app.route("/gravadora/<int:id>", methods=["GET"])
def buscar_gravadora(id):
    gravadora= gravadora_service.obter_gravadora_por_id(id)
    if not gravadora:
        return jsonify({"message": "Gravadora não encontrado"}), 404
    return jsonify(gravadora)

@app.route("/gravadora", methods=["POST"])
def adicionar_ravadora():
    dados=request.json
    if not dados:
        return jsonify({"message": "Dados inválidos"}), 400
    
    required=["nome", "diretor", "ano_criacao", "nacionalidade"]
    if not all(campo in dados for campo in required):
        return jsonify({"message": "Campos obrigatórios faltandob"}), 400
    gravadora_criada= gravadora_service.criar_nova_grvadora(dados)
    return jsonify(gravadora_criada),201

@app.route("/gravadora/<int:id>", methods=["PUT"])
def atualizar_graadoa(id):
    dados=request.json
    if not dados:
        return jsonify({"message": "Dados inválidos"}), 400
    
    gravadora_atualizada= gravadora_service.atualizar_gravadora_exsitente(id,dados)
    if gravadora_atualizada:
        return jsonify(gravadora_atualizada)
    return jsonify({"message":"gravadora não encontrada"}),404

@app.route("/gravadora/<int:id>", methods=["DELETE"])
def deletar_gravadora(id):
    if gravadora_service.deletar_gravadora_existente(id):
        return jsonify({"message":"Gravadora deletada com scesso"}),200
    return jsonify({"message":"Gravadora não encontrada"}),404

#---------------------------------------------------------------
@app.route("/listar_musicas_gravadora", methods=["POST"])
def listar_por_gravadora():
    dados=request.json
    if not dados:
        return jsonify({"message":" gravadora não encontrada"}),400
    
    gravadora_nome=dados["nome"]

    return jsonify(gravadora_service.buscar_musica_por_gavadora(gravadora_nome)),200
    

if __name__=="__main__":
    with app.app_context():
        db_manager.db.create_all()
    app.run(debug=True)