#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para gerar INSERTs SQL a partir do CSV de Vendas Globais
"""

import csv
from datetime import datetime

# Caminhos dos arquivos
CSV_PATH = r'C:\Users\sheil\OneDrive\Documentos\atividade\int_emp-atividade1_etapa1\sheets\Vendas Globais.csv'
SQL_PATH = r'C:\Users\sheil\OneDrive\Documentos\atividade\int_emp-atividade1_etapa1\scripts\insert_vendas_globais_gerado.sql'

def formatar_valor(valor, tipo='string'):
    """Formata valores para SQL"""
    if not valor or valor.strip() == '':
        return 'NULL'
    
    if tipo == 'string':
        # Escapa aspas simples
        valor_escapado = valor.replace("'", "''")
        return f"'{valor_escapado}'"
    elif tipo == 'numero':
        return valor
    elif tipo == 'data':
        # Converte de DD/MM/YYYY para YYYY-MM-DD
        try:
            data = datetime.strptime(valor, '%d/%m/%Y')
            return f"'{data.strftime('%Y-%m-%d')}'"
        except:
            return 'NULL'
    return valor

def linha_valida(row):
    """Verifica se a linha tem dados válidos"""
    return bool(row.get('PedidoID', '').strip())

def gerar_insert(row):
    """Gera um comando INSERT a partir de uma linha do CSV"""
    valores = [
        formatar_valor(row['PedidoID'], 'numero'),
        formatar_valor(row['CategoriaID'], 'numero'),
        formatar_valor(row['CategoriaNome'], 'string'),
        formatar_valor(row['CategoriaDescrição'], 'string'),
        formatar_valor(row['ClienteID'], 'numero'),
        formatar_valor(row['ClienteNome'], 'string'),
        formatar_valor(row['ClienteContato'], 'string'),
        formatar_valor(row['ClienteCidade'], 'string'),
        formatar_valor(row['ClientePaísID'], 'string'),
        formatar_valor(row['ClientePaís'], 'string'),
        formatar_valor(row['Vendas Custo'], 'numero'),
        formatar_valor(row['Margem Bruta'], 'numero'),
        formatar_valor(row['Vendas'], 'numero'),
        formatar_valor(row['Desconto'], 'numero'),
        formatar_valor(row['Frete'], 'numero'),
        formatar_valor(row['Qtde'], 'numero'),
        formatar_valor(row['Data'], 'data'),
        formatar_valor(row['VendedorID'], 'numero'),
        formatar_valor(row['ProdutoID'], 'numero'),
        formatar_valor(row['ProdutoNome'], 'string'),
        formatar_valor(row['TransportadoraID'], 'numero'),
        formatar_valor(row['FornecedorID'], 'numero')
    ]
    
    valores_str = ', '.join(valores)
    return f"({valores_str})"

def main():
    print("🔄 Lendo arquivo CSV...")
    
    try:
        with open(CSV_PATH, 'r', encoding='utf-8-sig') as csv_file:
            reader = csv.DictReader(csv_file)
            todas_linhas = list(reader)
            # Filtra apenas linhas válidas (não vazias)
            linhas = [row for row in todas_linhas if linha_valida(row)]
            
            # Debug: mostra as colunas encontradas
            if linhas:
                print(f"📋 Colunas encontradas: {list(linhas[0].keys())[:5]}...")
                print(f"📋 Linhas válidas: {len(linhas)} de {len(todas_linhas)} totais")
        
        total_linhas = len(linhas)
        print(f"✅ {total_linhas} registros encontrados no CSV")
        
        print("🔄 Gerando script SQL...")
        
        with open(SQL_PATH, 'w', encoding='utf-8') as sql_file:
            # Cabeçalho
            sql_file.write("-- ========================================\n")
            sql_file.write("-- INSERT AUTOMATIZADO - VENDAS GLOBAIS\n")
            sql_file.write(f"-- Total de registros: {total_linhas}\n")
            sql_file.write(f"-- Gerado automaticamente em: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
            sql_file.write("-- ========================================\n\n")
            
            # Inicia o INSERT (batch de 500 registros por vez para não sobrecarregar)
            batch_size = 500
            total_batches = (total_linhas + batch_size - 1) // batch_size
            
            for batch_num in range(total_batches):
                inicio = batch_num * batch_size
                fim = min(inicio + batch_size, total_linhas)
                
                sql_file.write(f"-- Batch {batch_num + 1}/{total_batches} (registros {inicio + 1} a {fim})\n")
                sql_file.write("INSERT INTO vendas_globais (\n")
                sql_file.write("    pedido_id, categoria_id, categoria_nome, categoria_descricao,\n")
                sql_file.write("    cliente_id, cliente_nome, cliente_contato, cliente_cidade,\n")
                sql_file.write("    cliente_pais_id, cliente_pais, vendas_custo, margem_bruta,\n")
                sql_file.write("    vendas, desconto, frete, qtde, data, vendedor_id,\n")
                sql_file.write("    produto_id, produto_nome, transportadora_id, fornecedor_id\n")
                sql_file.write(") VALUES\n")
                
                # Gera os valores
                for i, row in enumerate(linhas[inicio:fim]):
                    insert_values = gerar_insert(row)
                    separador = ',' if i < (fim - inicio - 1) else ';'
                    sql_file.write(f"{insert_values}{separador}\n")
                
                sql_file.write("\n")
                
                # Mostra progresso
                if (batch_num + 1) % 5 == 0 or batch_num == total_batches - 1:
                    percentual = ((batch_num + 1) / total_batches) * 100
                    print(f"   Progresso: {percentual:.1f}% ({fim}/{total_linhas} registros)")
        
        print(f"\n✅ Script SQL gerado com sucesso!")
        print(f"📁 Arquivo: {SQL_PATH}")
        print(f"\n📊 Estatísticas:")
        print(f"   - Total de registros: {total_linhas}")
        print(f"   - Total de batches: {total_batches}")
        print(f"   - Registros por batch: {batch_size}")
        print(f"\n🚀 Para executar:")
        print(f"   psql -U postgres -d vendas -f insert_vendas_globais_gerado.sql")
        
    except FileNotFoundError:
        print(f"❌ ERRO: Arquivo CSV não encontrado em: {CSV_PATH}")
        print("   Verifique se o caminho está correto.")
    except Exception as e:
        print(f"❌ ERRO: {str(e)}")

if __name__ == "__main__":
    main()
