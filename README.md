# Market Data Pipeline com PySpark

Pipeline de engenharia de dados para ingestão, processamento e armazenamento de dados históricos de mercado financeiro utilizando PySpark.

O projeto consome dados da API da Alpha Vantage e estrutura as informações em um Data Lake organizado em camadas Bronze, Silver e Gold.

---

## Objetivo

Construir um pipeline de dados financeiro seguindo boas práticas de engenharia de dados:

- Ingestão via API REST
- Processamento distribuído com Spark
- Estruturação em camadas (Bronze, Silver, Gold)
- Persistência em formato Parquet
- Versionamento com Git
- Uso de variáveis de ambiente para segurança

Os dados utilizados correspondem a informações históricas de ações listadas na B3 (Bolsa de Valores do Brasil), como por exemplo PETR4 (Petrobras).

---

## Arquitetura

O projeto segue a arquitetura clássica de Data Lake em três camadas:

### 🥉 Bronze
Dados brutos exatamente como retornados pela API.

### 🥈 Silver
Dados tratados, tipados e padronizados.

### 🥇 Gold
Dados enriquecidos com métricas analíticas (ex: média móvel de 7 dias).


## ⚙️ Tecnologias Utilizadas
- Python 3.11
- PySpark
- Parquet
- python-dotenv
- Git
- Java (OpenJDK)

---

## 🔐 Configuração do Ambiente
### Criar ambiente virtual
python -m venv venv
.\venv\Scripts\activate
### Instalar dependências
pip install -r requirements.txt

### Configurar variável de ambiente
Criar um arquivo `.env` na raiz do projeto:
ALPHA_VANTAGE_API_KEY=SUA_CHAVE_AQUI
A chave pode ser obtida gratuitamente no site da Alpha Vantage.

---

## ▶️ Como Executar

Com o ambiente virtual ativado, execute:


- .\venv\Scripts\activate
- python main.py


O pipeline irá:

1. Extrair dados da API
2. Criar DataFrame Spark
3. Salvar camada Bronze
4. Transformar para Silver
5. Gerar camada Gold
6. Persistir tudo em formato Parquet

---

## 📈 Métricas Implementadas

- Conversão e tipagem de colunas
- Estruturação em camadas Bronze/Silver/Gold
- Cálculo de média móvel de 7 dias

---

## Possíveis implementações futuras

- Particionamento por ano/mês
- Logging estruturado em arquivo
- Orquestração com Airflow
- Containerização com Docker
- Integração com Delta Lake

---

## 👨‍💻 Autor

Fernando Milani Venerando
Projeto de Engenharia de Dados
