# 🎯 Sistema de Análise de Vendas Globais

Sistema de análise de dados de vendas com dashboard interativo, Jupyter Notebook e scripts SQL.

---

## 📊 Sobre o Projeto

Análise de dados de vendas globais com:
- 29 Fornecedores
- 3 Transportadoras  
- 9 Vendedores
- 2.172 Registros de Vendas

**Componentes:**
- Dashboard Web com 10 gráficos interativos
- Scripts SQL para criação e análise

---

## 🚀 Como Executar

### Pré-requisitos
- Python 3.8+
- PostgreSQL instalado e rodando

### Opção 1: Dashboard Web (Recomendado)

```bash
cd dashboard
start.bat
```

Acesse: **http://localhost:5000**

O sistema automaticamente:
- Cria o banco de dados `vendas`
- Cria as 4 tabelas  
- Insere todos os dados dos CSVs
- Inicia o servidor Flask

### Opção 2: Scripts SQL

```bash
psql -U postgres
CREATE DATABASE vendas;
\c vendas
\i scripts/setup_completo.sql
```

---

## 📁 Estrutura

```
├── dashboard/          # Dashboard web (Flask + Chart.js)
├── scripts/           # Scripts SQL e Python
└── sheets/            # Arquivos CSV
```

---

## 🔍 10 Queries Implementadas

1. Top 10 Clientes por Faturamento
2. Top 10 Produtos Mais Vendidos
3. Distribuição de Vendas por Categoria
4. Faturamento por Mês
5. Faturamento por País
6. Top 5 Fornecedores por Volume
7. Faturamento por Vendedor
8. Top 10 Transportadoras
9. Frete e Receita por Mês
10. Vendas na Europa por País

Disponíveis em:
- `scripts/script_queries.sql`
- `dashboard/server.py` (API)

---

## 🛠️ Tecnologias

**Backend:** Python, Flask, PostgreSQL  
**Frontend:** HTML, CSS, JavaScript, Chart.js

---

## 📜 Licença

Projeto educacional - Atividade de Integração Empresarial
