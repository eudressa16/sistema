from flask import Flask, render_template, request, redirect
from Usuarios import Usuarios


from banco import Banco


app = Flask(__name__)

# Página inicial (cadastro)
@app.route("/")
def index():
    return render_template("index.html")

# Salvar usuário
@app.route("/salvar", methods=["POST"])
def salvar():
    user = Usuarios()

    user.nome = request.form["nome"]
    user.telefone = request.form["telefone"]
    user.email = request.form["email"]
    user.usuario = request.form["usuario"]
    user.senha = request.form["senha"]

    user.insertUser()

    return redirect("/lista")

# Listar usuários
@app.route("/lista")
def lista():
    banco = Banco()
    c = banco.conexao.cursor()
    c.execute("SELECT * FROM usuarios")
    dados = c.fetchall()
    return render_template("lista.html", usuarios=dados)

# Excluir
@app.route("/excluir/<int:id>")
def excluir(id):
    user = Usuarios()
    user.idusuario = id
    user.deleteUser()
    return redirect("/lista")

# Editar (abrir tela)
@app.route("/editar/<int:id>")
def editar(id):
    user = Usuarios()
    user.selectUser(id)
    return render_template("editar.html", user=user)

# Atualizar
@app.route("/atualizar", methods=["POST"])
def atualizar():
    user = Usuarios()

    user.idusuario = request.form["id"]
    user.nome = request.form["nome"]
    user.telefone = request.form["telefone"]
    user.email = request.form["email"]
    user.usuario = request.form["usuario"]
    user.senha = request.form["senha"]

    user.updateUser()

    return redirect("/lista")

if __name__ == "__main__":
    app.run(debug=True)
