from flask import Flask, jsonify, request
from app.config.db_config import db
from app.repositories.genero_repository import GeneroRepository

app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///music.db"
app.config["SQLALCHEMY_TRACK_MODIFICATION"]=False
db.init_app(app)

genero_reposotory=GeneroRepository()

@app.route("/generos", methods=["GET"])
def get_generos():
    generos=genero_reposotory.listar()
    return jsonify(generos)

@app.route("/busca1",methods=["GET"])
def get_buscar():
    id=2
    buscar=genero_reposotory.buscar_id(id)
    if not buscar:
        return jsonify({"message":"genero não encontradp"}),404
    else:
        return buscar
    
@app.route("/add_gen", methods=["POST"])
def add_gen():
    dados=request.json
    if not dados:
        return jsonify({"message":"dados invalidos"}),400
    required=["nome","publico_alvo"]
    if not all(cam in dados for cam in required):
        return jsonify({"message":"Campos obrigatorios faltando"}),400
    genero_criado=genero_reposotory.adicionar_genero(dados)
    return jsonify(genero_criado)

@app.route("/generos/<int:id>",methods=["PUT"])
def update_genero(id):
    dados=request.json
    if not dados:
        return jsonify({"message":"Dados invalidos"}),400
    
    genero_atualizado=genero_reposotory.atualizar_genero(id,dados)
    if genero_atualizado:
        return jsonify(genero_atualizado)
    return jsonify({"message":"genero não encontrado"}),404

@app.route("/generos/<int:id>",methods=["DELETE"])
def delete_genero(id):
    if genero_reposotory.deletar_genero(id):
        return jsonify({"message": "genero deletado com sucesso"}), 200
    return jsonify({"message":"genero não encontrado"}),404

if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)