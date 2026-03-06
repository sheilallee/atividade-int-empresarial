#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Servidor Flask para fornecer dados do PostgreSQL para o dashboard
"""

from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import psycopg2
from psycopg2.extras import RealDictCursor
import os
import sys

app = Flask(__name__)
CORS(app)

# Configurações do banco de dados
DB_CONFIG = {
    'host': 'localhost',
    'database': 'vendas',
    'user': 'postgres',
    'password': 'postgres'
}

def get_db_connection():
    """Cria conexão com o banco de dados"""
    return psycopg2.connect(**DB_CONFIG, cursor_factory=RealDictCursor)

@app.route('/')
def index():
    """Serve o arquivo HTML principal"""
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    """Serve arquivos estáticos (CSS, JS)"""
    return send_from_directory('.', path)

@app.route('/api/query1')
def query1():
    """Top 10 maiores clientes"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            cliente_id,
            cliente_nome,
            SUM(vendas) AS total_vendas
        FROM vendas_globais
        GROUP BY cliente_id, cliente_nome
        ORDER BY total_vendas DESC
        LIMIT 10
    """)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(result)

@app.route('/api/query2')
def query2():
    """Top 3 países por vendas"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            cliente_pais_id,
            cliente_pais,
            SUM(vendas) AS total_vendas
        FROM vendas_globais
        GROUP BY cliente_pais_id, cliente_pais
        ORDER BY total_vendas DESC
        LIMIT 3
    """)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(result)

@app.route('/api/query3')
def query3():
    """Categorias mais vendidas no Brasil"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            categoria_id,
            categoria_nome,
            SUM(vendas) AS total_vendas
        FROM vendas_globais
        WHERE cliente_pais_id = 'BRA'
        GROUP BY categoria_id, categoria_nome
        ORDER BY total_vendas DESC
    """)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(result)

@app.route('/api/query4')
def query4():
    """Despesas com frete por transportadora"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            t.transportadora_id,
            t.transportadora_nome,
            SUM(vg.frete) AS total_frete
        FROM vendas_globais vg
        JOIN transportadoras t ON t.transportadora_id = vg.transportadora_id
        GROUP BY t.transportadora_id, t.transportadora_nome
        ORDER BY total_frete DESC
    """)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(result)

@app.route('/api/query5')
def query5():
    """Principais clientes de calçados masculinos na Alemanha"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            cliente_id,
            cliente_nome,
            SUM(vendas) AS total_vendas
        FROM vendas_globais
        WHERE categoria_nome = 'Men´s Footwear'
          AND cliente_pais_id = 'DEU'
        GROUP BY cliente_id, cliente_nome
        ORDER BY total_vendas DESC
        LIMIT 10
    """)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(result)

@app.route('/api/query6')
def query6():
    """Vendedores que mais dão descontos nos EUA"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            v.vendedor_id,
            v.vendedor_nome,
            SUM(vg.desconto) AS total_desconto
        FROM vendas_globais vg
        JOIN vendedores v ON v.vendedor_id = vg.vendedor_id
        WHERE vg.cliente_pais_id = 'USA'
        GROUP BY v.vendedor_id, v.vendedor_nome
        ORDER BY total_desconto DESC
    """)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(result)

@app.route('/api/query7')
def query7():
    """Fornecedores com maior margem em vestuário feminino"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            f.fornecedor_id,
            f.fornecedor_nome,
            SUM(vg.margem_bruta) AS total_margem_bruta
        FROM vendas_globais vg
        JOIN fornecedores f ON f.fornecedor_id = vg.fornecedor_id
        WHERE vg.categoria_nome = 'Womens wear'
        GROUP BY f.fornecedor_id, f.fornecedor_nome
        ORDER BY total_margem_bruta DESC
    """)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(result)

@app.route('/api/query8')
def query8():
    """Evolução anual de vendas 2009-2012"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            EXTRACT(YEAR FROM data)::INTEGER AS ano,
            SUM(vendas) AS total_vendas
        FROM vendas_globais
        WHERE EXTRACT(YEAR FROM data) BETWEEN 2009 AND 2012
        GROUP BY ano
        ORDER BY ano
    """)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(result)

@app.route('/api/query10')
def query10():
    """Vendas na Europa por país"""
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            cliente_pais_id,
            cliente_pais,
            SUM(vendas) AS total_vendas
        FROM vendas_globais
        WHERE cliente_pais_id IN (
            'AUT', 'BEL', 'CHE', 'DEU', 'DNK',
            'ESP', 'FIN', 'FRA', 'GBR', 'IRL',
            'ITA', 'NOR', 'POL', 'PRT', 'SWE'
        )
        GROUP BY cliente_pais_id, cliente_pais
        ORDER BY total_vendas DESC
    """)
    result = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(result)

if __name__ == '__main__':
    # Executa o setup do banco de dados automaticamente
    try:
        from setup_database import setup_database
        print("\n🔧 Verificando banco de dados...\n")
        if not setup_database():
            print("\n❌ Falha no setup do banco de dados")
            print("Por favor, verifique as configurações e tente novamente.")
            sys.exit(1)
    except Exception as e:
        print(f"\n⚠️ Aviso: Não foi possível executar o setup automático: {e}")
        print("Certifique-se de que o banco de dados está configurado corretamente.\n")
    
    print("\n" + "="*60)
    print("🚀 Servidor iniciado em http://localhost:5000")
    print("📊 Dashboard disponível em http://localhost:5000")
    print("="*60 + "\n")
    app.run(debug=True, port=5000)
