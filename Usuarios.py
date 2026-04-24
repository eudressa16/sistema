from banco import Banco

class Usuarios:

    def __init__(self, idusuario=0, nome="", telefone="",
                 email="", usuario="", senha=""):
        self.idusuario = idusuario
        self.nome = nome
        self.telefone = telefone
        self.email = email
        self.usuario = usuario
        self.senha = senha

    def insertUser(self):
        banco = Banco()
        c = banco.conexao.cursor()

        c.execute("""
        INSERT INTO usuarios (nome, telefone, email, usuario, senha)
        VALUES (?, ?, ?, ?, ?)
        """, (self.nome, self.telefone, self.email, self.usuario, self.senha))

        banco.conexao.commit()
        c.close()

    def deleteUser(self):
        banco = Banco()
        c = banco.conexao.cursor()

        c.execute("DELETE FROM usuarios WHERE idusuario=?", (self.idusuario,))
        banco.conexao.commit()
        c.close()

    def updateUser(self):
        banco = Banco()
        c = banco.conexao.cursor()

        c.execute("""
        UPDATE usuarios 
        SET nome=?, telefone=?, email=?, usuario=?, senha=?
        WHERE idusuario=?
        """, (self.nome, self.telefone, self.email, self.usuario, self.senha, self.idusuario))

        banco.conexao.commit()
        c.close()

    def selectUser(self, id):
        banco = Banco()
        c = banco.conexao.cursor()

        c.execute("SELECT * FROM usuarios WHERE idusuario=?", (id,))
        row = c.fetchone()

        if row:
            self.idusuario = row[0]
            self.nome = row[1]
            self.telefone = row[2]
            self.email = row[3]
            self.usuario = row[4]
            self.senha = row[5]

        c.close()
