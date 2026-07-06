#Projeto: API de Filmes 🎬

#Você vai criar uma API que gerencia uma lista de filmes.
#Metodos. get, put, post e delete



from flask import Flask, jsonify, request

app = Flask (__name__)

filmes = [
    {
        "id":1,
        "titulo":"Interestelar",
        "diretor":"Christopher Nolan",
        "ano":2014
    },
    {
        
        "id":2,
        "titulo":"Clube da Luta",
        "diretor":"David Fincher",
        "ano":1999
    },
    {
        
        "id":3,
        "titulo":"Matrix",
        "diretor":"Lana e Lilly Wachowski",
        "ano":1999
    }
    
]

#consultar
@app.route('/filmes', methods=['GET'])
def consultar_filmes():
    return jsonify(filmes)


#buscar filmes 
@app.route('/filmes/<int:id>', methods=['GET'])
def buscar_filmes(id):
    for filme in filmes: # percorre toda minha lista de filmes 
        if filme.get('id') == id:# se o id do filme for igual ao que foi informado oelo uduario, mostrrar ele
            return jsonify(filme) #retorna o filme escolhido por id

#modificar livro
@app.route('/filmes/<int:id>',  methods=['PUT'])
def alterar_filme(id):
    filme_alterado = request.get_json()#guarda o novo filme adicionado
    for indice, filme in enumerate (filmes):
        if filme.get('id')== id:
         filmes[indice].update(filme_alterado)
         return jsonify (filmes[indice])


#criar filme
@app.route('/filmes', methods=['POST'])
def criar_filme():
    novo_filme = request.get_json()
    filmes.append(novo_filme)
    return jsonify(filmes)




#deletar filme
def deletar_filme(id):
    for indice, filme in enumerate(filmes):
        if filme.get('id') == id:
            del filmes[indice]
    return jsonify (filmes)

    


app.run(port=5000, host='localhost', debug=True)