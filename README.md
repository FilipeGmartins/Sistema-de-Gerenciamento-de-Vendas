# Sistema de Vendas - CustomTkinter + PostgreSQL

Sistema completo de gerenciamento de vendas com interface moderna em CustomTkinter e banco de dados PostgreSQL.

## 🎯 Funcionalidades

### ✅ Autenticação e Controle de Acesso
- Login com token de autenticação
- Dois níveis de acesso:
  - **Gerente** (Token: 4321): Acesso completo - inserir, editar, deletar
  - **Funcionário** (Token: 1234): Apenas visualização (read-only)

### ✅ Gerenciamento de Tabelas
- **Cliente**: Inserir, listar, deletar clientes
- **Funcionário**: Listar e deletar funcionários
- **Produto**: Inserir novos produtos, listar e deletar
- **Venda**: Visualizar vendas
- **Item de Venda**: Visualizar itens de cada venda
- **Pagamento**: Visualizar registros de pagamento
- **Views**:
  - `vw_resumo_vendas`: Resumo agregado de vendas
  - `vw_estoque_baixo`: Produtos com estoque baixo

### ✅ Interface Moderna
- CustomTkinter com tema escuro
- Checkboxes para seleção múltipla
- Dropdown para navegar entre tabelas
- Validação de formulários
- Confirmação com token antes de operações sensíveis

## 📋 Estrutura do Projeto

```
sistema_vendas_python_completo/
├── main.py                    # Aplicação principal
├── db.py                      # Conexão com banco de dados
├── cliente.py                 # Operações com cliente
├── produto.py                 # Operações com produto
├── .env                       # Variáveis de ambiente
├── requirements.txt           # Dependências Python
├── CONFIGURACAO_PGADMIN.md    # Guia de configuração
├── .gitignore                 # Arquivos ignorados pelo Git
└── .venv/                     # Ambiente virtual Python
```

## 🚀 Como Executar

### 1. Pré-requisitos
- Python 3.14+
- PostgreSQL 18.1+
- pgAdmin 4 (para gerenciar o banco)

### 2. Configurar Ambiente

```powershell
# Ativar ambiente virtual
.\.venv\Scripts\Activate

# Instalar dependências
pip install -r requirements.txt
```

### 3. Configurar Banco de Dados

- Abra pgAdmin em `http://localhost/pgadmin4`
- Configure conexão conforme [CONFIGURACAO_PGADMIN.md](CONFIGURACAO_PGADMIN.md)
- Verifique se as tabelas estão criadas:
  ```sql
  SELECT * FROM cliente;
  SELECT * FROM produto;
  ```

### 4. Executar Aplicação

```powershell
python main.py
```

## 🔐 Credenciais Padrão

### Banco de Dados
| Campo | Valor |
|-------|-------|
| Host | localhost |
| Port | 5432 |
| Database | sistema_vendas |
| User | postgres |
| Password | 1234 |

### Tokens de Acesso
| Token | Tipo | Permissões |
|-------|------|-----------|
| 1234 | Funcionário | Apenas visualização |
| 4321 | Gerente | Completo (inserir, deletar) |

## 📊 Banco de Dados

### Tabelas
- **cliente**: ID, Nome, Email, Telefone, Data de Criação
- **funcionario**: ID, Nome, Cargo
- **produto**: ID, Nome, Preço, Estoque
- **venda**: ID, Data, Cliente, Funcionário
- **item_venda**: ID, Venda, Produto, Quantidade, Preço Unitário
- **pagamento**: ID, Venda, Tipo, Valor, Data

### Views
- **vw_resumo_vendas**: Agregação de vendas por cliente e funcionário
- **vw_estoque_baixo**: Produtos com estoque inferior a 50 unidades

## 🛠️ Dependências

```
customtkinter==5.2.0
python-dotenv==1.0.0
psycopg[binary]>=3.0.0
```

Ver arquivo `requirements.txt` para lista completa.

## 📝 Variáveis de Ambiente (.env)

```env
DB_MODE=local
LOCAL_DB_HOST=localhost
LOCAL_DB_PORT=5432
LOCAL_DB_NAME=sistema_vendas
LOCAL_DB_USER=postgres
LOCAL_DB_PASSWORD=1234
```

## 🐛 Troubleshooting

### "Connection refused"
- Verifique se PostgreSQL está rodando
- Confirme credenciais em `.env`

### "Tabelas não encontradas"
- Abra pgAdmin
- Crie as tabelas manualmente ou restaure um backup

### "Token inválido"
- Use token correto: `1234` (funcionário) ou `4321` (gerente)

## 📚 Documentação Adicional

- [Configuração pgAdmin](CONFIGURACAO_PGADMIN.md)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)
- [CustomTkinter Docs](https://customtkinter.tomschiavo.com/)

## 👤 Autor

Sistema desenvolvido para gerenciamento de vendas - 2026

## 📄 Licença

MIT License

---

**Status**: ✅ Funcional e pronto para uso
