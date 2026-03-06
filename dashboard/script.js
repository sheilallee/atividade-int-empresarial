// Configuração global do Chart.js
Chart.defaults.font.family = "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif";
Chart.defaults.font.size = 13;
Chart.defaults.color = '#64748b';

// Paleta de cores
const colors = {
    primary: '#2563eb',
    secondary: '#10b981',
    accent: '#f59e0b',
    danger: '#ef4444',
    purple: '#8b5cf6',
    pink: '#ec4899',
    cyan: '#06b6d4',
    indigo: '#6366f1',
    gradient: [
        '#667eea', '#764ba2', '#f093fb', '#4facfe',
        '#43e97b', '#fa709a', '#fee140', '#30cfd0'
    ]
};

// Gerar cores aleatórias da paleta
function getColors(count) {
    const baseColors = colors.gradient;
    const result = [];
    for (let i = 0; i < count; i++) {
        result.push(baseColors[i % baseColors.length]);
    }
    return result;
}

// Formatar valores em moeda
function formatCurrency(value) {
    return new Intl.NumberFormat('pt-BR', {
        style: 'currency',
        currency: 'BRL'
    }).format(value);
}

// Função genérica para buscar dados da API
async function fetchData(endpoint) {
    try {
        const response = await fetch(`http://localhost:5000/api/${endpoint}`);
        if (!response.ok) throw new Error('Erro ao buscar dados');
        return await response.json();
    } catch (error) {
        console.error(`Erro em ${endpoint}:`, error);
        return [];
    }
}

// Query 1: Top 10 Maiores Clientes
async function createChart1() {
    const data = await fetchData('query1');
    const ctx = document.getElementById('chart1').getContext('2d');
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.map(item => item.cliente_nome),
            datasets: [{
                label: 'Total de Vendas (R$)',
                data: data.map(item => parseFloat(item.total_vendas)),
                backgroundColor: getColors(data.length),
                borderWidth: 0,
                borderRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: (context) => formatCurrency(context.raw)
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        callback: (value) => formatCurrency(value)
                    }
                }
            }
        }
    });
}

// Query 2: Top 3 Países
async function createChart2() {
    const data = await fetchData('query2');
    const ctx = document.getElementById('chart2').getContext('2d');
    
    new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: data.map(item => item.cliente_pais),
            datasets: [{
                data: data.map(item => parseFloat(item.total_vendas)),
                backgroundColor: [colors.primary, colors.secondary, colors.accent],
                borderWidth: 3,
                borderColor: '#ffffff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 20,
                        font: {
                            size: 14
                        }
                    }
                },
                tooltip: {
                    callbacks: {
                        label: (context) => {
                            const label = context.label || '';
                            const value = formatCurrency(context.raw);
                            return `${label}: ${value}`;
                        }
                    }
                }
            }
        }
    });
}

// Query 3: Categorias no Brasil
async function createChart3() {
    const data = await fetchData('query3');
    const ctx = document.getElementById('chart3').getContext('2d');
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.map(item => item.categoria_nome),
            datasets: [{
                label: 'Vendas no Brasil (R$)',
                data: data.map(item => parseFloat(item.total_vendas)),
                backgroundColor: colors.secondary,
                borderWidth: 0,
                borderRadius: 8
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: (context) => formatCurrency(context.raw)
                    }
                }
            },
            scales: {
                x: {
                    beginAtZero: true,
                    ticks: {
                        callback: (value) => formatCurrency(value)
                    }
                }
            }
        }
    });
}

// Query 4: Frete por Transportadora
async function createChart4() {
    const data = await fetchData('query4');
    const ctx = document.getElementById('chart4').getContext('2d');
    
    new Chart(ctx, {
        type: 'pie',
        data: {
            labels: data.map(item => item.transportadora_nome),
            datasets: [{
                data: data.map(item => parseFloat(item.total_frete)),
                backgroundColor: [colors.purple, colors.pink, colors.cyan],
                borderWidth: 3,
                borderColor: '#ffffff'
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 20,
                        font: {
                            size: 14
                        }
                    }
                },
                tooltip: {
                    callbacks: {
                        label: (context) => {
                            const label = context.label || '';
                            const value = formatCurrency(context.raw);
                            return `${label}: ${value}`;
                        }
                    }
                }
            }
        }
    });
}

// Query 5: Calçados Masculinos Alemanha
async function createChart5() {
    const data = await fetchData('query5');
    const ctx = document.getElementById('chart5').getContext('2d');
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.map(item => item.cliente_nome),
            datasets: [{
                label: 'Vendas (R$)',
                data: data.map(item => parseFloat(item.total_vendas)),
                backgroundColor: colors.indigo,
                borderWidth: 0,
                borderRadius: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: (context) => formatCurrency(context.raw)
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        callback: (value) => formatCurrency(value)
                    }
                }
            }
        }
    });
}

// Query 6: Descontos por Vendedor nos EUA
async function createChart6() {
    const data = await fetchData('query6');
    const ctx = document.getElementById('chart6').getContext('2d');
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.map(item => item.vendedor_nome),
            datasets: [{
                label: 'Total de Descontos (R$)',
                data: data.map(item => parseFloat(item.total_desconto)),
                backgroundColor: colors.danger,
                borderWidth: 0,
                borderRadius: 8
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: (context) => formatCurrency(context.raw)
                    }
                }
            },
            scales: {
                x: {
                    beginAtZero: true,
                    ticks: {
                        callback: (value) => formatCurrency(value)
                    }
                }
            }
        }
    });
}

// Query 7: Fornecedores com Maior Margem
async function createChart7() {
    const data = await fetchData('query7');
    console.log('📊 Query 7 - Total de fornecedores:', data.length);
    console.log('📊 Query 7 - Dados:', data);
    const ctx = document.getElementById('chart7').getContext('2d');
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.map(item => item.fornecedor_nome),
            datasets: [{
                label: 'Margem Bruta (R$)',
                data: data.map(item => parseFloat(item.total_margem_bruta)),
                backgroundColor: getColors(data.length),
                borderWidth: 0,
                borderRadius: 8
            }]
        },
        options: {
            indexAxis: 'y',  // Barras horizontais
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: (context) => {
                            const nome = context.label;
                            const valor = formatCurrency(context.raw);
                            return `${nome}: ${valor}`;
                        }
                    }
                },
                // Mostrar valores nas barras
                datalabels: false
            },
            scales: {
                x: {
                    beginAtZero: true,
                    ticks: {
                        callback: (value) => formatCurrency(value)
                    }
                },
                y: {
                    ticks: {
                        autoSkip: false,  // Mostra todos os labels
                        font: {
                            size: 12
                        }
                    }
                }
            }
        }
    });
}

// Query 8: Evolução Anual
async function createChart8() {
    const data = await fetchData('query8');
    const ctx = document.getElementById('chart8').getContext('2d');
    
    new Chart(ctx, {
        type: 'line',
        data: {
            labels: data.map(item => item.ano.toString()),
            datasets: [{
                label: 'Vendas Anuais (R$)',
                data: data.map(item => parseFloat(item.total_vendas)),
                borderColor: colors.primary,
                backgroundColor: colors.primary + '20',
                borderWidth: 3,
                tension: 0.4,
                fill: true,
                pointRadius: 6,
                pointHoverRadius: 8,
                pointBackgroundColor: colors.primary,
                pointBorderColor: '#ffffff',
                pointBorderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: (context) => formatCurrency(context.raw)
                    }
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: {
                        callback: (value) => formatCurrency(value)
                    }
                }
            }
        }
    });
}

// Query 10: Vendas na Europa
async function createChart10() {
    const data = await fetchData('query10');
    console.log('📊 Query 10 - Total de países:', data.length);
    console.log('📊 Query 10 - Dados:', data);
    const ctx = document.getElementById('chart10').getContext('2d');
    
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: data.map(item => item.cliente_pais),
            datasets: [{
                label: 'Vendas na Europa (R$)',
                data: data.map(item => parseFloat(item.total_vendas)),
                backgroundColor: getColors(data.length),
                borderWidth: 0,
                borderRadius: 8
            }]
        },
        options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: false,  // Permite altura customizada
            plugins: {
                legend: {
                    display: false
                },
                tooltip: {
                    callbacks: {
                        label: (context) => {
                            const pais = context.label;
                            const valor = formatCurrency(context.raw);
                            return `${pais}: ${valor}`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    beginAtZero: true,
                    ticks: {
                        callback: (value) => formatCurrency(value)
                    }
                },
                y: {
                    ticks: {
                        autoSkip: false,  // Mostra todos os labels
                        font: {
                            size: 12
                        }
                    }
                }
            }
        }
    });
}

// Inicializar todos os gráficos quando a página carregar
document.addEventListener('DOMContentLoaded', async () => {
    console.log('📊 Carregando gráficos...');
    
    await Promise.all([
        createChart1(),
        createChart2(),
        createChart3(),
        createChart4(),
        createChart5(),
        createChart6(),
        createChart7(),
        createChart8(),
        createChart10()
    ]);
    
    console.log('✅ Todos os gráficos carregados!');
});
