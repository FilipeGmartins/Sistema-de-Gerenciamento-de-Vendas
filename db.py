
import psycopg
import sqlite3
import os
from dotenv import load_dotenv

# Carregar variáveis de ambiente do arquivo .env
load_dotenv()

def conectar():
    """
    Conecta ao banco de dados conforme configurado em DB_MODE no .env
    
    Modos disponíveis:
    - local: PostgreSQL local (use pgAdmin para gerenciar)
    - supabase: Banco PostgreSQL na nuvem (Supabase)
    - sqlite: Banco local em arquivo (sem configuração necessária)
    
    Se a conexão falhar, tenta o próximo modo automaticamente.
    """
    
    db_mode = os.getenv('DB_MODE', 'local').lower()
    
    # Tentar modo PRIMARY
    if db_mode == 'local':
        conn = _conectar_local()
        if conn:
            return conn
    elif db_mode == 'supabase':
        conn = _conectar_supabase()
        if conn:
            return conn
    
    # Fallback para SQLite
    return _conectar_sqlite()


def _conectar_local():
    """Conecta a PostgreSQL local (com pgAdmin)"""
    try:
        host = os.getenv('LOCAL_DB_HOST', 'localhost')
        port = os.getenv('LOCAL_DB_PORT', '5432')
        dbname = os.getenv('LOCAL_DB_NAME', 'sistema_vendas')
        user = os.getenv('LOCAL_DB_USER', 'postgres')
        password = os.getenv('LOCAL_DB_PASSWORD', '')
        
        if not password:
            print("⚠ LOCAL_DB_PASSWORD não configurada no .env")
            return None
        
        dsn = f"postgresql://{user}:{password}@{host}:{port}/{dbname}?sslmode=disable"
        conn = psycopg.connect(dsn, connect_timeout=5)
        
        # Criar tabela se não existir
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cliente (
                id SERIAL PRIMARY KEY,
                nome VARCHAR(100) NOT NULL,
                email VARCHAR(100) NOT NULL,
                telefone VARCHAR(20) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        cursor.close()
        
        print("✓ Conectado ao PostgreSQL Local (pgAdmin)")
        return conn
    except Exception as e:
        print(f"⚠ Erro ao conectar ao PostgreSQL Local: {str(e)}")
        return None


def _conectar_supabase():
    """Conecta ao Supabase PostgreSQL"""
    try:
        host = os.getenv('SUPABASE_HOST')
        port = os.getenv('SUPABASE_PORT', '6543')
        dbname = os.getenv('SUPABASE_DB', 'postgres')
        user = os.getenv('SUPABASE_USER', 'postgres')
        password = os.getenv('SUPABASE_PASSWORD')
        
        if not host or not password:
            print("⚠ SUPABASE_HOST ou SUPABASE_PASSWORD não configuradas")
            return None
        
        dsn = f"postgresql://{user}:{password}@{host}:{port}/{dbname}?sslmode=require"
        conn = psycopg.connect(dsn, connect_timeout=5)
        
        # Criar tabela se não existir
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cliente (
                id BIGINT PRIMARY KEY GENERATED ALWAYS AS IDENTITY,
                nome VARCHAR(100) NOT NULL,
                email VARCHAR(100) NOT NULL,
                telefone VARCHAR(20) NOT NULL,
                created_at TIMESTAMP DEFAULT NOW()
            )
        ''')
        conn.commit()
        cursor.close()
        
        print("✓ Conectado ao Supabase PostgreSQL")
        return conn
    except Exception as e:
        print(f"⚠ Erro ao conectar ao Supabase: {str(e)}")
        return None


def _conectar_sqlite():
    """Conecta ao SQLite local como fallback"""
    try:
        conn = sqlite3.connect('sistema_vendas.db', check_same_thread=False)
        conn.row_factory = sqlite3.Row
        
        # Criar tabela se não existir
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cliente (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT NOT NULL,
                telefone TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        conn.commit()
        cursor.close()
        
        print("✓ Usando SQLite Local (sistema_vendas.db)")
        return conn
    except Exception as e:
        print(f"✗ Erro ao conectar ao SQLite: {str(e)}")
        raise Exception(f"Erro crítico ao conectar ao banco: {str(e)}")
