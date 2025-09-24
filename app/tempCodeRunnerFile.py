artista_criado = artista_service.criar_novo_artista(dados)
    return jsonify(artista_criado), 201