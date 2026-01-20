# Configuração pgAdmin - Sistema de Vendas

## Requisitos
- PostgreSQL 18.1 instalado
- pgAdmin 4 instalado
- Python 3.14+ com as dependências do projeto

## Passo 1: Iniciar o PostgreSQL (se não estiver rodando)

### Windows
```powershell
# Verificar se o serviço PostgreSQL está rodando
Get-Service | Where-Object {$_.Name -like '*postgres*'} | Format-Table

# Se não estiver rodando, iniciar:
Start-Service postgresql-x64-18
```

### Linux/Mac
```bash
# Iniciar o serviço PostgreSQL
sudo systemctl start postgresql

# Verificar status
sudo systemctl status postgresql
```

## Passo 2: Acessar pgAdmin

1. **Abrir o navegador** e acesse: `http://localhost/pgadmin4`
2. **Login**:
   - Email: `admin@example.com` (padrão)
   - Senha: A senha que você definiu na instalação

## Passo 3: Conectar ao Banco de Dados

### No pgAdmin 4:

1. **Clique em "Servers"** no lado esquerdo
2. **Clique com botão direito → Register → Server**
3. **Abra a aba "General"** e preencha:
   - **Name**: `sistema_vendas` (ou qualquer nome)
   
4. **Abra a aba "Connection"** e preencha:
   - **Host name/address**: `localhost`
   - **Port**: `5432`
   - **Database**: `sistema_vendas`
   - **Username**: `postgres`
   - **Password**: `1234` (conforme .env)
   - **Save password?**: Marque "Yes"

5. **Clique em "Save"**

## Passo 4: Verificar a Conexão

- Após conectar, você verá a árvore de banco de dados no lado esquerdo
- Expanda **"Servers" → "sistema_vendas" → "Databases" → "sistema_vendas"**
- Você deve ver as tabelas:
  - `cliente`
  - `funcionario`
  - `produto`
  - `venda`
  - `item_venda`
  - `pagamento`

## Passo 5: Variáveis de Ambiente (.env)

O arquivo `.env` já deve estar configurado:

```env
DB_MODE=local
LOCAL_DB_HOST=localhost
LOCAL_DB_PORT=5432
LOCAL_DB_NAME=sistema_vendas
LOCAL_DB_USER=postgres
LOCAL_DB_PASSWORD=1234
```

## Passo 6: Executar o Sistema

```powershell
# Ativar ambiente virtual
.\.venv\Scripts\Activate

# Instalar dependências (se necessário)
pip install -r requirements.txt

# Executar aplicação
python main.py
```

## Troubleshooting

### Erro: "Connection refused"
- Verifique se PostgreSQL está rodando
- Confirme que as credenciais em .env estão corretas
- Teste com: `python testar_conexao.py`

### Erro: "Database 'sistema_vendas' does not exist"
- Execute no pgAdmin:
  ```sql
  CREATE DATABASE sistema_vendas;
  ```

### Erro: "Tabelas não encontradas"
- Execute no pgAdmin Query Tool:
  ```sql
  SELECT * FROM cliente;
  ```
- Se retornar erro, as tabelas ainda não foram criadas

## Gerenciar Dados no pgAdmin

### Ver dados de uma tabela:
1. Expanda a tabela desejada em **"Schemas" → "public" → "Tables"**
2. Clique com botão direito → **"View/Edit Data" → "All Rows"**

### Executar queries customizadas:
1. Clique em **"Tools" → "Query Tool"**
2. Escreva a query e clique em **"Execute"**

### Fazer backup:
1. Clique com botão direito na database
2. **"Backup..."** e escolha local/opções

## Credenciais Padrão

| Item | Valor |
|------|-------|
| Host | localhost |
| Port | 5432 |
| Database | sistema_vendas |
| User | postgres |
| Password | 1234 |

**Importante**: Altere a senha em produção!

## Documentação Oficial

- PostgreSQL: https://www.postgresql.org/docs/
- pgAdmin: https://www.pgadmin.org/docs/
- psycopg (driver Python): https://www.psycopg.org/
