#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de inicialização automática do banco de dados
Cria tabelas e insere dados se ainda não existirem
"""

import psycopg2
from psycopg2 import sql
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import csv
import os
from datetime import datetime

# Configurações
DB_CONFIG = {
    'host': 'localhost',
    'user': 'postgres',
    'password': 'postgres'
}

DB_NAME = 'vendas'

# Caminhos dos arquivos
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SHEETS_DIR = os.path.join(BASE_DIR, 'sheets')
SCRIPTS_DIR = os.path.join(BASE_DIR, 'scripts')

def check_database_exists():
    """Verifica se o banco de dados existe"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()
        
        cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (DB_NAME,))
        exists = cur.fetchone() is not None
        
        cur.close()
        conn.close()
        return exists
    except Exception as e:
        print(f"❌ Erro ao verificar banco: {e}")
        return False

def create_database():
    """Cria o banco de dados se não existir"""
    try:
        conn = psycopg2.connect(**DB_CONFIG)
        conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = conn.cursor()
        
        print(f"📦 Criando banco de dados '{DB_NAME}'...")
        cur.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(DB_NAME)))
        
        cur.close()
        conn.close()
        print(f"✅ Banco de dados '{DB_NAME}' criado com sucesso!")
        return True
    except Exception as e:
        print(f"❌ Erro ao criar banco: {e}")
        return False

def get_db_connection():
    """Conecta ao banco de dados vendas"""
    config = DB_CONFIG.copy()
    config['database'] = DB_NAME
    return psycopg2.connect(**config)

def table_exists(cur, table_name):
    """Verifica se uma tabela existe"""
    cur.execute("""
        SELECT EXISTS (
            SELECT FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_name = %s
        )
    """, (table_name,))
    return cur.fetchone()[0]

def table_has_data(cur, table_name):
    """Verifica se uma tabela tem dados"""
    cur.execute(sql.SQL("SELECT COUNT(*) FROM {}").format(sql.Identifier(table_name)))
    return cur.fetchone()[0] > 0

def create_tables(conn):
    """Cria todas as tabelas necessárias"""
    cur = conn.cursor()
    
    print("\n📋 Verificando e criando tabelas...")
    
    # Tabela fornecedores
    if not table_exists(cur, 'fornecedores'):
        print("   Criando tabela 'fornecedores'...")
        cur.execute("""
            CREATE TABLE fornecedores (
                fornecedor_id   INTEGER      NOT NULL,
                fornecedor_nome VARCHAR(100) NOT NULL,
                CONSTRAINT pk_fornecedores PRIMARY KEY (fornecedor_id)
            )
        """)
        print("   ✅ Tabela 'fornecedores' criada")
    else:
        print("   ℹ️  Tabela 'fornecedores' já existe")
    
    # Tabela transportadoras
    if not table_exists(cur, 'transportadoras'):
        print("   Criando tabela 'transportadoras'...")
        cur.execute("""
            CREATE TABLE transportadoras (
                transportadora_id   INTEGER      NOT NULL,
                transportadora_nome VARCHAR(100) NOT NULL,
                CONSTRAINT pk_transportadoras PRIMARY KEY (transportadora_id)
            )
        """)
        print("   ✅ Tabela 'transportadoras' criada")
    else:
        print("   ℹ️  Tabela 'transportadoras' já existe")
    
    # Tabela vendedores
    if not table_exists(cur, 'vendedores'):
        print("   Criando tabela 'vendedores'...")
        cur.execute("""
            CREATE TABLE vendedores (
                vendedor_id   INTEGER      NOT NULL,
                vendedor_nome VARCHAR(100) NOT NULL,
                CONSTRAINT pk_vendedores PRIMARY KEY (vendedor_id)
            )
        """)
        print("   ✅ Tabela 'vendedores' criada")
    else:
        print("   ℹ️  Tabela 'vendedores' já existe")
    
    # Tabela vendas_globais
    if not table_exists(cur, 'vendas_globais'):
        print("   Criando tabela 'vendas_globais'...")
        cur.execute("""
            CREATE TABLE vendas_globais (
                venda_id            SERIAL          NOT NULL,
                pedido_id           INTEGER         NOT NULL,
                categoria_id        INTEGER,
                categoria_nome      VARCHAR(100),
                categoria_descricao VARCHAR(200),
                cliente_id          INTEGER,
                cliente_nome        VARCHAR(150),
                cliente_contato     VARCHAR(150),
                cliente_cidade      VARCHAR(100),
                cliente_pais_id     CHAR(3),
                cliente_pais        VARCHAR(100),
                vendas_custo        NUMERIC(14, 4),
                margem_bruta        NUMERIC(14, 4),
                vendas              NUMERIC(14, 4),
                desconto            NUMERIC(14, 4),
                frete               NUMERIC(14, 4),
                qtde                INTEGER,
                data                DATE,
                vendedor_id         INTEGER,
                produto_id          INTEGER,
                produto_nome        VARCHAR(200),
                transportadora_id   INTEGER,
                fornecedor_id       INTEGER,
                CONSTRAINT pk_vendas_globais        PRIMARY KEY (venda_id),
                CONSTRAINT fk_vg_vendedor           FOREIGN KEY (vendedor_id)
                    REFERENCES vendedores (vendedor_id),
                CONSTRAINT fk_vg_transportadora     FOREIGN KEY (transportadora_id)
                    REFERENCES transportadoras (transportadora_id),
                CONSTRAINT fk_vg_fornecedor         FOREIGN KEY (fornecedor_id)
                    REFERENCES fornecedores (fornecedor_id)
            )
        """)
        print("   ✅ Tabela 'vendas_globais' criada")
    else:
        print("   ℹ️  Tabela 'vendas_globais' já existe")
    
    conn.commit()
    cur.close()

def insert_fornecedores(conn):
    """Insere dados dos fornecedores se não existirem"""
    cur = conn.cursor()
    
    if table_has_data(cur, 'fornecedores'):
        print("   ℹ️  Tabela 'fornecedores' já possui dados")
        cur.close()
        return
    
    print("   Inserindo dados em 'fornecedores'...")
    csv_path = os.path.join(SHEETS_DIR, 'Fornecedores.csv')
    
    with open(csv_path, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        count = 0
        for row in reader:
            cur.execute(
                "INSERT INTO fornecedores (fornecedor_id, fornecedor_nome) VALUES (%s, %s)",
                (row['FornecedorID'], row['FornecedorNome'])
            )
            count += 1
    
    conn.commit()
    print(f"   ✅ {count} fornecedores inseridos")
    cur.close()

def insert_transportadoras(conn):
    """Insere dados das transportadoras se não existirem"""
    cur = conn.cursor()
    
    if table_has_data(cur, 'transportadoras'):
        print("   ℹ️  Tabela 'transportadoras' já possui dados")
        cur.close()
        return
    
    print("   Inserindo dados em 'transportadoras'...")
    csv_path = os.path.join(SHEETS_DIR, 'Transportadoras.csv')
    
    with open(csv_path, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        count = 0
        for row in reader:
            cur.execute(
                "INSERT INTO transportadoras (transportadora_id, transportadora_nome) VALUES (%s, %s)",
                (row['TransportadoraID'], row['TransportadoraNome'])
            )
            count += 1
    
    conn.commit()
    print(f"   ✅ {count} transportadoras inseridas")
    cur.close()

def insert_vendedores(conn):
    """Insere dados dos vendedores se não existirem"""
    cur = conn.cursor()
    
    if table_has_data(cur, 'vendedores'):
        print("   ℹ️  Tabela 'vendedores' já possui dados")
        cur.close()
        return
    
    print("   Inserindo dados em 'vendedores'...")
    csv_path = os.path.join(SHEETS_DIR, 'Vendedores.csv')
    
    with open(csv_path, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        count = 0
        for row in reader:
            cur.execute(
                "INSERT INTO vendedores (vendedor_id, vendedor_nome) VALUES (%s, %s)",
                (row['VendedorID'], row['VendedorNome'])
            )
            count += 1
    
    conn.commit()
    print(f"   ✅ {count} vendedores inseridos")
    cur.close()

def insert_vendas_globais(conn):
    """Insere dados das vendas globais se não existirem"""
    cur = conn.cursor()
    
    if table_has_data(cur, 'vendas_globais'):
        print("   ℹ️  Tabela 'vendas_globais' já possui dados")
        cur.close()
        return
    
    print("   Inserindo dados em 'vendas_globais' (pode demorar um pouco)...")
    csv_path = os.path.join(SHEETS_DIR, 'Vendas Globais.csv')
    
    with open(csv_path, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        count = 0
        batch = []
        
        for row in reader:
            # Verifica se a linha tem dados válidos
            if not row.get('PedidoID', '').strip():
                continue
            
            # Converte data de DD/MM/YYYY para YYYY-MM-DD
            try:
                data = datetime.strptime(row['Data'], '%d/%m/%Y').strftime('%Y-%m-%d')
            except:
                data = None
            
            batch.append((
                row['PedidoID'],
                row.get('CategoriaID') or None,
                row.get('CategoriaNome') or None,
                row.get('CategoriaDescrição') or None,
                row.get('ClienteID') or None,
                row.get('ClienteNome') or None,
                row.get('ClienteContato') or None,
                row.get('ClienteCidade') or None,
                row.get('ClientePaísID') or None,
                row.get('ClientePaís') or None,
                row.get('Vendas Custo') or None,
                row.get('Margem Bruta') or None,
                row.get('Vendas') or None,
                row.get('Desconto') or None,
                row.get('Frete') or None,
                row.get('Qtde') or None,
                data,
                row.get('VendedorID') or None,
                row.get('ProdutoID') or None,
                row.get('ProdutoNome') or None,
                row.get('TransportadoraID') or None,
                row.get('FornecedorID') or None
            ))
            
            count += 1
            
            # Insere em lotes de 500 para performance
            if len(batch) >= 500:
                cur.executemany("""
                    INSERT INTO vendas_globais (
                        pedido_id, categoria_id, categoria_nome, categoria_descricao,
                        cliente_id, cliente_nome, cliente_contato, cliente_cidade,
                        cliente_pais_id, cliente_pais, vendas_custo, margem_bruta,
                        vendas, desconto, frete, qtde, data, vendedor_id,
                        produto_id, produto_nome, transportadora_id, fornecedor_id
                    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """, batch)
                conn.commit()
                print(f"      {count} registros inseridos...", end='\r')
                batch = []
        
        # Insere o restante
        if batch:
            cur.executemany("""
                INSERT INTO vendas_globais (
                    pedido_id, categoria_id, categoria_nome, categoria_descricao,
                    cliente_id, cliente_nome, cliente_contato, cliente_cidade,
                    cliente_pais_id, cliente_pais, vendas_custo, margem_bruta,
                    vendas, desconto, frete, qtde, data, vendedor_id,
                    produto_id, produto_nome, transportadora_id, fornecedor_id
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, batch)
            conn.commit()
    
    print(f"   ✅ {count} vendas inseridas                    ")
    cur.close()

def setup_database():
    """Função principal de setup do banco de dados"""
    print("=" * 60)
    print("  🚀 SETUP AUTOMÁTICO DO BANCO DE DADOS")
    print("=" * 60)
    
    # Verifica e cria o banco se necessário
    if not check_database_exists():
        print(f"\n📦 Banco de dados '{DB_NAME}' não existe")
        if not create_database():
            print("❌ Falha ao criar banco de dados")
            return False
    else:
        print(f"\n✅ Banco de dados '{DB_NAME}' já existe")
    
    # Conecta ao banco
    try:
        conn = get_db_connection()
    except Exception as e:
        print(f"❌ Erro ao conectar ao banco: {e}")
        return False
    
    try:
        # Cria tabelas
        create_tables(conn)
        
        # Insere dados
        print("\n📊 Inserindo dados...")
        insert_fornecedores(conn)
        insert_transportadoras(conn)
        insert_vendedores(conn)
        insert_vendas_globais(conn)
        
        print("\n" + "=" * 60)
        print("  ✅ SETUP CONCLUÍDO COM SUCESSO!")
        print("=" * 60)
        
        # Mostra estatísticas
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM fornecedores")
        fornecedores_count = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM transportadoras")
        transportadoras_count = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM vendedores")
        vendedores_count = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM vendas_globais")
        vendas_count = cur.fetchone()[0]
        cur.close()
        
        print(f"\n📊 Estatísticas do banco:")
        print(f"   • Fornecedores: {fornecedores_count}")
        print(f"   • Transportadoras: {transportadoras_count}")
        print(f"   • Vendedores: {vendedores_count}")
        print(f"   • Vendas: {vendas_count}")
        print()
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"\n❌ Erro durante o setup: {e}")
        conn.rollback()
        conn.close()
        return False

if __name__ == '__main__':
    setup_database()
