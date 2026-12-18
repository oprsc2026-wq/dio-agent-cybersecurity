import sqlite3

def criar_banco():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE usuarios (usuario TEXT, senha TEXT)")
    cursor.execute("INSERT INTO usuarios VALUES ('admin', 'senha_super_secreta')")
    conn.commit()
    return conn

def login(conn, usuario, senha):
    cursor = conn.cursor()
    # TODO: monte aqui a consulta SQL juntando usuario e senha direto na string
    #query = f"SELECT * FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}'"
    query = "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?"
    cursor.execute(query, (usuario, senha))
    #cursor.execute(query)
    return cursor.fetchone() is not None

conn = criar_banco()
u = input("Usuário: ")
s = input("Senha: ")

if login(conn, u, s):
    print("Login realizado com sucesso!")
else:
    print("Usuário ou senha inválidos.")