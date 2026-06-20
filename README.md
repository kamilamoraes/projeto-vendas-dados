Superstore Admin - Dashboard de Vendas Avançado

Este projeto consiste em uma solução analítica de dados de ponta a ponta desenvolvida para transformar dados brutos de varejo em um painel administrativo interativo para a tomada de decisões, substituindo ferramentas tradicionais de BI por uma interface web personalizada.

Demonstração da Interface
O painel visual foi estruturado com foco em uma experiência limpa, corporativa e de alta legibilidade:
- Menu Lateral: Navegação intuitiva para alternar o foco do gerenciamento.
- Cards de KPI: Indicadores financeiros globais destacados no topo da página.
- Tabelas Analíticas: Exibição organizada do desempenho por mercado regional e eficiência de categorias de produtos.

Arquitetura do Projeto

O ecossistema está dividido em duas camadas principais:

1. Camada de Dados (Back-end)
- Python 3.x: Linguagem utilizada para a esteira de tratamento e modelagem de dados.
- Pandas: Biblioteca responsável pela extração do arquivo bruto e pela higienização inicial das colunas.
- SQLAlchemy: Engine utilizada para criar a tradução e comunicação entre o script Python e o ambiente SQL.
- SQLite: Banco de dados relacional em memória utilizado para executar agregações e consultas analíticas de alta performance.

2. Camada de Apresentação (Front-end)
- HTML5: Estruturação semântica do esqueleto do dashboard, incluindo tabelas, listas e blocos de conteúdo.
- CSS3: Design system moderno baseado em Flexbox, com tipografia limpa, paleta de cores focada no ambiente corporativo (tons de ardósia, esmeralda e azul) e efeitos visuais como transições e realces ao passar o mouse (hover).

Estrutura do Repositório

A árvore de arquivos do projeto está organizada da seguinte forma:

```bash
PROJETO_VENDAS_DADOS/
│
├── data/
│   └── SampleSuperstore.csv     # Base de dados original com os registros brutos
│
├── consultas_sql.py            # Motor Python que gera a base SQLite e executa as queries
├── Projeto_Vendas_Dados.py     # Script complementar de manipulação de dados
├── index.html                  # Interface estrutural do Dashboard (Front-end)
├── style.css                   # Arquivo de styles e identidade visual (CSS)
└── README.md                   # Documentação técnica do projeto (este arquivo)