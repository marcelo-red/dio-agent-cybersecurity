import sqlite3


def fazer_login(usuario, senha, caminho_banco="banco_de_dados.db"):
    """Valida as credenciais sem interpretar os valores como parte do SQL."""
    query = """
        SELECT 1
        FROM usuarios
        WHERE username = ? AND password = ?
        LIMIT 1
    """

    conexao = sqlite3.connect(caminho_banco)
    try:
        resultado = conexao.execute(query, (usuario, senha)).fetchone()
    finally:
        conexao.close()

    if resultado:
        return "Acesso Permitido!"
    return "Acesso Negado."
