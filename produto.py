
from tkinter import messagebox

def inserir(cursor, conn, nome, preco, estoque):
    cursor.execute(
        "INSERT INTO produto (nome, preco, estoque) VALUES (%s, %s, %s)",
        (nome, preco, estoque)
    )
    conn.commit()
    messagebox.showinfo("Sucesso", "Produto inserido com sucesso")
