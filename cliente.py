
from tkinter import messagebox

def inserir(conn, cursor, nome, email, telefone):
    """
    Insere um novo cliente no banco de dados.
    Funciona tanto com PostgreSQL quanto SQLite.
    """
    try:
        # Detectar se é SQLite ou PostgreSQL pelo tipo de driver
        if hasattr(conn, 'commit'):  # ambos têm commit
            # Verificar se é SQLite
            if hasattr(cursor, 'description'):
                # PostgreSQL
                cursor.execute(
                    "INSERT INTO cliente (nome, email, telefone) VALUES (%s, %s, %s)",
                    (nome, email, telefone)
                )
            else:
                # SQLite
                cursor.execute(
                    "INSERT INTO cliente (nome, email, telefone) VALUES (?, ?, ?)",
                    (nome, email, telefone)
                )
        
        conn.commit()
        messagebox.showinfo("Sucesso", "Cliente inserido com sucesso!")
    except Exception as e:
        try:
            conn.rollback()
        except:
            pass
        messagebox.showerror("Erro", f"Erro ao inserir cliente: {str(e)}")

def listar(cursor):
    """
    Lista todos os clientes do banco de dados.
    Funciona tanto com PostgreSQL quanto SQLite.
    """
    try:
        cursor.execute("SELECT id, nome, email, telefone FROM cliente ORDER BY id DESC")
        resultados = cursor.fetchall()
        
        # Converter sqlite3.Row para tuplas se necessário
        if resultados and hasattr(resultados[0], 'keys'):
            return [tuple(row) for row in resultados]
        
        return resultados
    except Exception as e:
        raise Exception(f"Erro ao listar clientes: {str(e)}")
