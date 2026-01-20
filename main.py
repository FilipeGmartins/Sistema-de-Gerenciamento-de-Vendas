import customtkinter as ctk
from tkinter import messagebox
from db import conectar
import cliente
import produto
import sys

# Definir codificação UTF-8
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

# Configurar tema do CustomTkinter
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Variáveis globais
conn = None
cursor = None
conexao_ativa = False
usuario_tipo = None  # "gerente" ou "funcionario"
clientes_vars = {}  # Dicionário para armazenar variáveis das checkboxes
tabela_selecionada_atual = "cliente"  # Rastrear qual tabela está sendo listada
selecionados_vars = {}  # Dicionário para checkboxes de outras tabelas

# Tokens de acesso
TOKENS = {
    "1234": "funcionario",
    "4321": "gerente"
}

try:
    conn = conectar()
    cursor = conn.cursor()
    conexao_ativa = True
    print("✓ Conexão com PostgreSQL estabelecida com sucesso!")
except Exception as e:
    print(f"✗ Erro de conexão: {str(e)}")
    conexao_ativa = False


def validar_token(token):
    """Valida o token e retorna o tipo de usuário"""
    return TOKENS.get(token)


def tela_login():
    """Cria a tela de login"""
    
    global usuario_tipo
    usuario_tipo = None  # Inicializar
    
    login_window = ctk.CTk()
    login_window.title("Login - Sistema de Vendas")
    login_window.geometry("400x350")
    login_window.resizable(False, False)
    
    # Frame principal
    frame = ctk.CTkFrame(login_window)
    frame.pack(padx=20, pady=20, fill="both", expand=True)
    
    # Título
    titulo = ctk.CTkLabel(frame, text="Sistema de Vendas", font=("Helvetica", 24, "bold"))
    titulo.pack(pady=(0, 30))
    
    # Subtítulo
    subtitulo = ctk.CTkLabel(frame, text="Faça Login", font=("Helvetica", 14))
    subtitulo.pack(pady=(0, 20))
    
    # Label Token
    label_token = ctk.CTkLabel(frame, text="Token de Acesso:", font=("Helvetica", 12, "bold"))
    label_token.pack(anchor="w", pady=(0, 5))
    
    # Entry Token
    token_entry = ctk.CTkEntry(
        frame,
        placeholder_text="Digite seu token",
        height=40,
        show="*"  # Mascara o token
    )
    token_entry.pack(fill="x", pady=(0, 20))
    
    def fazer_login():
        """Valida o token e faz o login"""
        global usuario_tipo
        
        token = token_entry.get().strip()
        
        if not token:
            messagebox.showwarning("Aviso", "Digite o token!")
            return
        
        tipo_usuario = validar_token(token)
        
        if not tipo_usuario:
            messagebox.showerror("Erro", "Token inválido!")
            token_entry.delete(0, ctk.END)
            return
        
        usuario_tipo = tipo_usuario
        messagebox.showinfo("Sucesso", f"Bem-vindo, {tipo_usuario.upper()}!")
        login_window.destroy()
    
    # Botão Login
    btn_login = ctk.CTkButton(
        frame,
        text="Entrar",
        command=fazer_login,
        height=40,
        font=("Helvetica", 12, "bold")
    )
    btn_login.pack(fill="x")
    
    # Bind Enter
    token_entry.bind("<Return>", lambda e: fazer_login())
    
    login_window.mainloop()
    
    return usuario_tipo is not None


def inserir_cliente():
    """Insere um novo cliente"""
    if not conexao_ativa:
        messagebox.showerror("Erro", "Conexão não disponível!")
        return
    
    # Pedir token para inserir
    token_window = ctk.CTkToplevel(root)
    token_window.title("Confirmar Token")
    token_window.geometry("300x150")
    token_window.resizable(False, False)
    
    frame = ctk.CTkFrame(token_window)
    frame.pack(padx=20, pady=20, fill="both", expand=True)
    
    label = ctk.CTkLabel(frame, text="Confirme seu token:", font=("Helvetica", 12))
    label.pack(pady=(0, 10))
    
    token_entry = ctk.CTkEntry(frame, placeholder_text="Digite seu token", show="*", height=35)
    token_entry.pack(fill="x", pady=(0, 10))
    
    def confirmar():
        token = token_entry.get().strip()
        tipo = validar_token(token)
        
        if not tipo:
            messagebox.showerror("Erro", "Token inválido!")
            return
        
        if tipo != usuario_tipo:
            messagebox.showerror("Erro", "Token não corresponde ao usuário atual!")
            return
        
        # Inserir cliente
        try:
            nome = nome_entry.get().strip()
            email = email_entry.get().strip()
            telefone = telefone_entry.get().strip()
            
            if not nome or not email or not telefone:
                messagebox.showwarning("Aviso", "Todos os campos são obrigatórios!")
                return
            
            cliente.inserir(conn, cursor, nome, email, telefone)
            
            # Limpar campos
            nome_entry.delete(0, ctk.END)
            email_entry.delete(0, ctk.END)
            telefone_entry.delete(0, ctk.END)
            
            messagebox.showinfo("Sucesso", "Cliente inserido com sucesso!")
            listar_clientes()
            token_window.destroy()
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao inserir: {str(e)}")
    
    btn_confirmar = ctk.CTkButton(frame, text="Confirmar", command=confirmar, height=35)
    btn_confirmar.pack(fill="x")
    
    token_entry.focus()
    token_entry.bind("<Return>", lambda e: confirmar())


def inserir_produto():
    """Abre dialog para inserir novo produto (apenas gerente)"""
    global tabela_selecionada
    
    if usuario_tipo != "gerente":
        messagebox.showerror("Erro", "Apenas gerentes podem inserir produtos!")
        return
    
    if not conexao_ativa:
        messagebox.showerror("Erro", "Conexão não disponível!")
        return
    
    # Criar janela de inserção
    produto_window = ctk.CTkToplevel()
    produto_window.title("Inserir Novo Produto")
    produto_window.geometry("380x450")
    produto_window.resizable(False, False)
    
    frame = ctk.CTkFrame(produto_window)
    frame.pack(padx=20, pady=20, fill="both", expand=True)
    
    # Título
    titulo = ctk.CTkLabel(frame, text="Novo Produto", font=("Helvetica", 14, "bold"))
    titulo.pack(pady=(0, 15))
    
    # Campo Nome
    label_nome = ctk.CTkLabel(frame, text="Nome do Produto:", font=("Helvetica", 11, "bold"))
    label_nome.pack(anchor="w", pady=(0, 5))
    nome_produto_entry = ctk.CTkEntry(frame, placeholder_text="Digite o nome do produto", height=35)
    nome_produto_entry.pack(fill="x", pady=(0, 10))
    
    # Campo Preço
    label_preco = ctk.CTkLabel(frame, text="Preço:", font=("Helvetica", 11, "bold"))
    label_preco.pack(anchor="w", pady=(0, 5))
    preco_entry = ctk.CTkEntry(frame, placeholder_text="Digite o preço (ex: 99.90)", height=35)
    preco_entry.pack(fill="x", pady=(0, 10))
    
    # Campo Estoque
    label_estoque = ctk.CTkLabel(frame, text="Quantidade em Estoque:", font=("Helvetica", 11, "bold"))
    label_estoque.pack(anchor="w", pady=(0, 5))
    estoque_entry = ctk.CTkEntry(frame, placeholder_text="Digite a quantidade", height=35)
    estoque_entry.pack(fill="x", pady=(0, 15))
    
    # Token para confirmação
    label_token = ctk.CTkLabel(frame, text="Confirme com seu token:", font=("Helvetica", 11, "bold"))
    label_token.pack(anchor="w", pady=(0, 5))
    token_entry = ctk.CTkEntry(frame, placeholder_text="Digite seu token", show="*", height=35)
    token_entry.pack(fill="x", pady=(0, 15))
    
    def confirmar():
        token = token_entry.get().strip()
        tipo = validar_token(token)
        
        if not tipo or tipo != "gerente":
            messagebox.showerror("Erro", "Token de gerente inválido!")
            return
        
        try:
            nome = nome_produto_entry.get().strip()
            preco_str = preco_entry.get().strip()
            estoque_str = estoque_entry.get().strip()
            
            if not nome or not preco_str or not estoque_str:
                messagebox.showwarning("Aviso", "Preencha todos os campos!")
                return
            
            # Converter para tipos corretos
            try:
                preco = float(preco_str)
                estoque = int(estoque_str)
            except ValueError:
                messagebox.showerror("Erro", "Preço deve ser um número decimal e estoque um número inteiro!")
                return
            
            if preco <= 0 or estoque < 0:
                messagebox.showerror("Erro", "Preço deve ser positivo e estoque não pode ser negativo!")
                return
            
            # Inserir produto
            cursor.execute(
                "INSERT INTO produto (nome, preco, estoque) VALUES (%s, %s, %s)",
                (nome, preco, estoque)
            )
            conn.commit()
            
            messagebox.showinfo("Sucesso", "Produto inserido com sucesso!")
            if tabela_selecionada.get() == "produto":
                listar_tabela("produto")
            produto_window.destroy()
            
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao inserir: {str(e)}")
    
    # Botão Confirmar
    btn_confirmar = ctk.CTkButton(
        frame,
        text="Confirmar",
        command=confirmar,
        height=40,
        font=("Helvetica", 12, "bold"),
        fg_color="#4CAF50"
    )
    btn_confirmar.pack(fill="x", pady=(0, 5))
    
    # Botão Cancelar
    btn_cancelar = ctk.CTkButton(
        frame,
        text="Cancelar",
        command=produto_window.destroy,
        height=40,
        font=("Helvetica", 12, "bold"),
        fg_color="#FF9800"
    )
    btn_cancelar.pack(fill="x")
    
    nome_produto_entry.focus()


def deletar_cliente_prompt():
    """Abre dialog para deletar clientes selecionados (apenas gerente)"""
    if usuario_tipo != "gerente":
        messagebox.showerror("Erro", "Apenas gerentes podem deletar clientes!")
        return
    
    # Obter IDs selecionados
    selecionados = [cliente_id for cliente_id, var in clientes_vars.items() if var.get()]
    
    if not selecionados:
        messagebox.showwarning("Aviso", "Selecione pelo menos um cliente para deletar!")
        return
    
    # Confirmar token
    token_window = ctk.CTkToplevel(root)
    token_window.title("Confirmar Deleção")
    token_window.geometry("300x150")
    token_window.resizable(False, False)
    
    frame = ctk.CTkFrame(token_window)
    frame.pack(padx=20, pady=20, fill="both", expand=True)
    
    label = ctk.CTkLabel(
        frame,
        text=f"Deletar {len(selecionados)} cliente(s)?\nConfirme seu token:",
        font=("Helvetica", 11)
    )
    label.pack(pady=(0, 10))
    
    token_entry = ctk.CTkEntry(frame, placeholder_text="Digite seu token", show="*", height=35)
    token_entry.pack(fill="x", pady=(0, 10))
    
    def confirmar_delete():
        token = token_entry.get().strip()
        tipo = validar_token(token)
        
        if not tipo or tipo != "gerente":
            messagebox.showerror("Erro", "Token de gerente inválido!")
            return
        
        if not conexao_ativa:
            messagebox.showerror("Erro", "Conexão não disponível!")
            return
        
        try:
            for cliente_id in selecionados:
                cursor.execute("DELETE FROM cliente WHERE id = %s", (cliente_id,))
            conn.commit()
            messagebox.showinfo("Sucesso", f"{len(selecionados)} cliente(s) deletado(s) com sucesso!")
            listar_clientes()
            token_window.destroy()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao deletar: {str(e)}")
    
    btn_confirmar = ctk.CTkButton(frame, text="Confirmar", command=confirmar_delete, height=35, fg_color="#FF6B6B")
    btn_confirmar.pack(fill="x")
    
    token_entry.focus()
    token_entry.bind("<Return>", lambda e: confirmar_delete())


def deletar_selecionados_prompt():
    """Deleta os registros selecionados da tabela atual"""
    global tabela_selecionada_atual, selecionados_vars
    
    # Pegar IDs selecionados
    selecionados = [id_val for id_val, var in selecionados_vars.items() if var.get()]
    
    if not selecionados:
        messagebox.showwarning("Aviso", "Nenhum registro selecionado!")
        return
    
    # Mapa de nomes de colunas ID para cada tabela
    id_col_map = {
        "funcionario": "id_funcionario",
        "produto": "id_produto",
        "venda": "id_venda",
        "item_venda": "id_item",
        "pagamento": "id_pagamento"
    }
    
    if tabela_selecionada_atual not in id_col_map:
        messagebox.showerror("Erro", "Não é possível deletar desta tabela!")
        return
    
    token_window = ctk.CTkToplevel()
    token_window.title("Confirmar Deleção")
    token_window.geometry("300x150")
    token_window.resizable(False, False)
    
    frame = ctk.CTkFrame(token_window)
    frame.pack(padx=20, pady=20, fill="both", expand=True)
    
    label = ctk.CTkLabel(
        frame,
        text=f"Deletar {len(selecionados)} registro(s)?\nConfirme seu token:",
        font=("Helvetica", 11)
    )
    label.pack(pady=(0, 10))
    
    token_entry = ctk.CTkEntry(frame, placeholder_text="Digite seu token", show="*", height=35)
    token_entry.pack(fill="x", pady=(0, 10))
    
    def confirmar_delete():
        token = token_entry.get().strip()
        tipo = validar_token(token)
        
        if not tipo or tipo != "gerente":
            messagebox.showerror("Erro", "Token de gerente inválido!")
            return
        
        if not conexao_ativa:
            messagebox.showerror("Erro", "Conexão não disponível!")
            return
        
        try:
            id_col = id_col_map[tabela_selecionada_atual]
            for id_val in selecionados:
                cursor.execute(f"DELETE FROM {tabela_selecionada_atual} WHERE {id_col} = %s", (id_val,))
            conn.commit()
            messagebox.showinfo("Sucesso", f"{len(selecionados)} registro(s) deletado(s) com sucesso!")
            listar_tabela(tabela_selecionada_atual)
            token_window.destroy()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao deletar: {str(e)}")
    
    btn_confirmar = ctk.CTkButton(frame, text="Confirmar", command=confirmar_delete, height=35, fg_color="#FF6B6B")
    btn_confirmar.pack(fill="x")
    
    token_entry.focus()
    token_entry.bind("<Return>", lambda e: confirmar_delete())


def listar_clientes():
    """Lista todos os clientes com checkboxes"""
    global clientes_vars
    
    if not conexao_ativa:
        resultado_label.configure(text="Clientes Cadastrados: [Conexão não disponível]")
        # Limpar frame
        for widget in resultado_frame.winfo_children():
            widget.destroy()
        return
    
    try:
        clientes = cliente.listar(cursor)
        
        # Limpar frame anterior
        for widget in resultado_frame.winfo_children():
            widget.destroy()
        
        # Resetar dicionário de variáveis
        clientes_vars = {}
        
        if not clientes:
            label_vazio = ctk.CTkLabel(
                resultado_frame,
                text="Nenhum cliente cadastrado",
                font=("Helvetica", 11),
                text_color="gray"
            )
            label_vazio.pack(pady=20)
            resultado_label.configure(text="Clientes Cadastrados: 0")
        else:
            resultado_label.configure(text=f"Clientes Cadastrados: {len(clientes)}")
            
            # Criar scrollable frame
            scrollable = ctk.CTkScrollableFrame(resultado_frame)
            scrollable.pack(fill="both", expand=True, padx=0, pady=0)
            
            for c in clientes:
                cliente_id = c[0]
                nome = c[1]
                email = c[2]
                telefone = c[3]
                
                # Frame para cada cliente
                cliente_frame = ctk.CTkFrame(scrollable, fg_color="gray25")
                cliente_frame.pack(fill="x", pady=5, padx=0)
                
                # Checkbox (desabilitado para funcionário)
                var = ctk.BooleanVar()
                clientes_vars[cliente_id] = var
                
                checkbox = ctk.CTkCheckBox(
                    cliente_frame,
                    text="",
                    variable=var,
                    state="normal" if usuario_tipo == "gerente" else "disabled"
                )
                checkbox.pack(side="left", padx=10, pady=10)
                
                # Informações do cliente
                info_text = f"ID: {cliente_id} | {nome} | {email} | {telefone}"
                label = ctk.CTkLabel(cliente_frame, text=info_text, font=("Courier", 10), justify="left")
                label.pack(side="left", fill="x", expand=True, padx=0, pady=10)
        
    except Exception as e:
        resultado_label.configure(text=f"Clientes Cadastrados: [Erro]")
        # Limpar frame
        for widget in resultado_frame.winfo_children():
            widget.destroy()
        
        label_erro = ctk.CTkLabel(
            resultado_frame,
            text=f"Erro ao listar: {str(e)}",
            font=("Helvetica", 10),
            text_color="#FF6B6B"
        )
        label_erro.pack(pady=20)


def listar_tabela(nome_tabela):
    """Lista qualquer tabela do banco de dados com checkboxes para seleção"""
    global tabela_selecionada_atual, selecionados_vars
    
    tabela_selecionada_atual = nome_tabela
    selecionados_vars = {}  # Resetar checkboxes
    
    if not conexao_ativa:
        resultado_label.configure(text=f"[Conexão não disponível]")
        for widget in resultado_frame.winfo_children():
            widget.destroy()
        return
    
    try:
        # Limpar frame anterior
        for widget in resultado_frame.winfo_children():
            widget.destroy()
        
        # Determinar colunas e query - USAR NOMES REAIS DAS TABELAS
        id_col = None  # Coluna de ID para as checkboxes
        
        if nome_tabela == "cliente":
            listar_clientes()
            return
        elif nome_tabela == "funcionario":
            cursor.execute("SELECT id_funcionario, nome, cargo FROM funcionario ORDER BY id_funcionario DESC")
            titulo = "Funcionários"
            id_col = "id_funcionario"
        elif nome_tabela == "produto":
            cursor.execute("SELECT id_produto, nome, preco, estoque FROM produto ORDER BY id_produto DESC")
            titulo = "Produtos"
            id_col = "id_produto"
        elif nome_tabela == "venda":
            cursor.execute("SELECT id_venda, data_venda, id_cliente, id_funcionario FROM venda ORDER BY id_venda DESC")
            titulo = "Vendas"
            id_col = "id_venda"
        elif nome_tabela == "item_venda":
            cursor.execute("SELECT id_item, id_venda, id_produto, quantidade, preco_unitario FROM item_venda ORDER BY id_item DESC")
            titulo = "Itens de Venda"
            id_col = "id_item"
        elif nome_tabela == "pagamento":
            cursor.execute("SELECT id_pagamento, id_venda, tipo, valor, data_pagamento FROM pagamento ORDER BY id_pagamento DESC")
            titulo = "Pagamentos"
            id_col = "id_pagamento"
        elif nome_tabela == "vw_resumo_vendas":
            cursor.execute("SELECT * FROM vw_resumo_vendas LIMIT 100")
            titulo = "Resumo de Vendas"
        elif nome_tabela == "vw_estoque_baixo":
            cursor.execute("SELECT * FROM vw_estoque_baixo")
            titulo = "Estoque Baixo"
        else:
            return
        
        registros = cursor.fetchall()
        
        resultado_label.configure(text=f"{titulo}: {len(registros)} registros")
        
        if not registros:
            label_vazio = ctk.CTkLabel(
                resultado_frame,
                text=f"Nenhum registro em {nome_tabela}",
                font=("Helvetica", 11),
                text_color="gray"
            )
            label_vazio.pack(pady=20)
        else:
            # Criar scrollable frame
            scrollable = ctk.CTkScrollableFrame(resultado_frame)
            scrollable.pack(fill="both", expand=True, padx=0, pady=0)
            
            # Cabeçalho com nomes de colunas
            if cursor.description:
                header_text = " | ".join([desc[0] for desc in cursor.description])
                header = ctk.CTkLabel(
                    scrollable,
                    text=header_text,
                    font=("Courier", 9, "bold"),
                    text_color="#4CAF50"
                )
                header.pack(fill="x", pady=5, padx=10)
                
                # Separador
                sep = ctk.CTkLabel(scrollable, text="─" * 120, font=("Courier", 8), text_color="gray30")
                sep.pack(fill="x", padx=10)
            
            # Registros
            for registro in registros:
                registro_frame = ctk.CTkFrame(scrollable, fg_color="gray25")
                registro_frame.pack(fill="x", pady=2, padx=0)
                
                # Checkbox se não for view
                if id_col and usuario_tipo == "gerente":
                    id_valor = registro[0]  # Primeira coluna é sempre o ID
                    var = ctk.BooleanVar()
                    selecionados_vars[id_valor] = var
                    
                    checkbox = ctk.CTkCheckBox(
                        registro_frame,
                        text="",
                        variable=var,
                        state="normal"
                    )
                    checkbox.pack(side="left", padx=5, pady=5)
                elif usuario_tipo != "gerente":
                    # Placeholder vazio para funcionário
                    placeholder = ctk.CTkLabel(registro_frame, text="", width=20)
                    placeholder.pack(side="left", padx=5)
                
                # Converter registro para string
                registro_text = " | ".join([str(col) if col is not None else "NULL" for col in registro])
                label = ctk.CTkLabel(
                    registro_frame,
                    text=registro_text,
                    font=("Courier", 9),
                    justify="left",
                    wraplength=0
                )
                label.pack(side="left", fill="x", expand=True, padx=5, pady=5, anchor="w")
        
    except Exception as e:
        resultado_label.configure(text=f"[Erro]")
        for widget in resultado_frame.winfo_children():
            widget.destroy()
        
        label_erro = ctk.CTkLabel(
            resultado_frame,
            text=f"Erro ao listar {nome_tabela}: {str(e)}",
            font=("Helvetica", 10),
            text_color="#FF6B6B"
        )
        label_erro.pack(pady=20)


def limpar_campos():
    """Limpa os campos de entrada"""
    nome_entry.delete(0, ctk.END)
    email_entry.delete(0, ctk.END)
    telefone_entry.delete(0, ctk.END)


def ao_fechar():
    """Fechar conexão ao encerrar"""
    try:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
    except:
        pass
    root.destroy()


# Fazer login
if not tela_login():
    print("Login cancelado!")
    sys.exit(0)

# Criar janela principal
root = ctk.CTk()
root.title("Sistema de Vendas")
root.geometry("750x750")
root.resizable(False, False)
root.protocol("WM_DELETE_WINDOW", ao_fechar)

# Frame principal
main_frame = ctk.CTkFrame(root)
main_frame.pack(padx=20, pady=20, fill="both", expand=True)

# Título com tipo de usuário
titulo = ctk.CTkLabel(
    main_frame,
    text=f"Sistema de Vendas - {usuario_tipo.upper()}",
    font=("Helvetica", 24, "bold")
)
titulo.pack(pady=(0, 10))

# Badge de permissões
if usuario_tipo == "gerente":
    badge_color = "#FF6B6B"
    badge_text = "🔓 Acesso Completo (Gerente)"
else:
    badge_color = "#4CAF50"
    badge_text = "👁️ Apenas Visualização (Funcionário)"

badge = ctk.CTkLabel(
    main_frame,
    text=badge_text,
    font=("Helvetica", 11),
    text_color=badge_color
)
badge.pack(pady=(0, 15))

# Frame para formulário
form_frame = ctk.CTkFrame(main_frame)
form_frame.pack(fill="x", pady=(0, 15))

# Campo Nome
label_nome = ctk.CTkLabel(form_frame, text="Nome:", font=("Helvetica", 12, "bold"))
label_nome.pack(anchor="w", pady=(0, 5))
nome_entry = ctk.CTkEntry(form_frame, placeholder_text="Digite o nome do cliente", height=35)
nome_entry.pack(fill="x", pady=(0, 10))

# Se for funcionário, desabilitar
if usuario_tipo == "funcionario":
    nome_entry.configure(state="disabled")

# Campo Email
label_email = ctk.CTkLabel(form_frame, text="Email:", font=("Helvetica", 12, "bold"))
label_email.pack(anchor="w", pady=(0, 5))
email_entry = ctk.CTkEntry(form_frame, placeholder_text="Digite o email do cliente", height=35)
email_entry.pack(fill="x", pady=(0, 10))

if usuario_tipo == "funcionario":
    email_entry.configure(state="disabled")

# Campo Telefone
label_telefone = ctk.CTkLabel(form_frame, text="Telefone:", font=("Helvetica", 12, "bold"))
label_telefone.pack(anchor="w", pady=(0, 5))
telefone_entry = ctk.CTkEntry(form_frame, placeholder_text="Digite o telefone do cliente", height=35)
telefone_entry.pack(fill="x")

if usuario_tipo == "funcionario":
    telefone_entry.configure(state="disabled")

# Frame para botões
button_frame = ctk.CTkFrame(main_frame)
button_frame.pack(fill="x", pady=15)

# Botão inserir (apenas gerente)
if usuario_tipo == "gerente":
    btn_inserir = ctk.CTkButton(
        button_frame,
        text="Inserir Cliente",
        command=inserir_cliente,
        height=40,
        font=("Helvetica", 12, "bold")
    )
    btn_inserir.pack(side="left", padx=(0, 5), fill="x", expand=True)
    
    btn_limpar = ctk.CTkButton(
        button_frame,
        text="Limpar",
        command=limpar_campos,
        height=40,
        font=("Helvetica", 12, "bold"),
        fg_color="#FF9800"
    )
    btn_limpar.pack(side="left", padx=(0, 5), fill="x", expand=True)
    
    btn_deletar = ctk.CTkButton(
        button_frame,
        text="Deletar Cliente",
        command=deletar_cliente_prompt,
        height=40,
        font=("Helvetica", 12, "bold"),
        fg_color="#FF6B6B"
    )
    btn_deletar.pack(side="left", padx=(0, 5), fill="x", expand=True)

# Frame para seleção de tabela
tabela_frame = ctk.CTkFrame(main_frame)
tabela_frame.pack(fill="x", pady=(10, 5))

label_tabela = ctk.CTkLabel(tabela_frame, text="Tabela a Listar:", font=("Helvetica", 11, "bold"))
label_tabela.pack(side="left", padx=(0, 10))

opcoes_tabelas = [
    "cliente",
    "funcionario",
    "produto",
    "venda",
    "item_venda",
    "pagamento",
    "vw_resumo_vendas",
    "vw_estoque_baixo"
]

tabela_selecionada = ctk.CTkComboBox(
    tabela_frame,
    values=opcoes_tabelas,
    state="readonly",
    width=150
)
tabela_selecionada.set("cliente")
tabela_selecionada.pack(side="left", padx=(0, 10))

btn_listar = ctk.CTkButton(
    tabela_frame,
    text="Listar",
    command=lambda: listar_tabela(tabela_selecionada.get()),
    height=35,
    font=("Helvetica", 11, "bold"),
    width=80
)
btn_listar.pack(side="left", padx=(0, 5))

# Botão inserir produto (apenas gerente)
if usuario_tipo == "gerente":
    btn_inserir_produto = ctk.CTkButton(
        tabela_frame,
        text="Inserir Produto",
        command=inserir_produto,
        height=35,
        font=("Helvetica", 11, "bold"),
        width=110,
        fg_color="#4CAF50"
    )
    btn_inserir_produto.pack(side="left", padx=(0, 5))

# Botão deletar (apenas gerente)
if usuario_tipo == "gerente":
    btn_deletar_tabela = ctk.CTkButton(
        tabela_frame,
        text="Deletar",
        command=deletar_selecionados_prompt,
        height=35,
        font=("Helvetica", 11, "bold"),
        width=80,
        fg_color="#FF6B6B"
    )
    btn_deletar_tabela.pack(side="left")

# Frame para resultado
resultado_label = ctk.CTkLabel(main_frame, text="Clientes Cadastrados:", font=("Helvetica", 12, "bold"))
resultado_label.pack(anchor="w", pady=(10, 5))

resultado_frame = ctk.CTkFrame(main_frame, fg_color="gray20")
resultado_frame.pack(fill="both", expand=True, padx=0, pady=0)

# Listar cliente ao iniciar
listar_tabela("cliente")

root.mainloop()
