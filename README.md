# 📊 Pipeline de Dados IoT com Python, Docker e PostgreSQL

## 📌 Descrição

Este projeto tem como objetivo construir um pipeline de dados completo para processar leituras de temperatura de dispositivos IoT.

O pipeline realiza as seguintes etapas:

* 📥 Extração de dados (arquivo CSV do Kaggle)
* 🔄 Transformação e limpeza com Python (Pandas)
* 💾 Armazenamento em banco de dados PostgreSQL (via Docker)
* 📊 Visualização com dashboard interativo utilizando Streamlit

---

## 🧠 Arquitetura do Projeto

```
CSV (Kaggle)
   ↓
Python (Pandas)
   ↓
PostgreSQL (Docker)
   ↓
Views SQL
   ↓
Dashboard (Streamlit)
```

---

## ⚙️ Tecnologias Utilizadas

* Python 3
* Pandas
* SQLAlchemy
* PostgreSQL
* Docker
* Streamlit
* Plotly

---

## 📁 Estrutura do Projeto

```
iot-pipeline/
│
├── data/
│   └── temperature_readings.csv
│
├── src/
│   ├── pipeline.py
│   └── dashboard.py
│
├── sql/
│   └── views.sql
│
├── README.md
```

---

## ▶️ Como Executar o Projeto

### 🔹 1. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/iot-pipeline.git
cd iot-pipeline
```

---

### 🔹 2. Criar ambiente virtual

```bash
python -m venv venv
```

Ativar:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

---

### 🔹 3. Instalar dependências

```bash
pip install pandas psycopg2-binary sqlalchemy streamlit plotly
```

---

### 🔹 4. Subir banco PostgreSQL com Docker

```bash
docker run --name postgres-iot \
-e POSTGRES_PASSWORD=123456 \
-e POSTGRES_DB=iot_db \
-p 5432:5432 \
-d postgres
```

---

### 🔹 5. Executar pipeline de dados

```bash
python src/pipeline.py
```

✔ Isso irá:

* Ler o CSV
* Tratar os dados
* Inserir no PostgreSQL

---

### 🔹 6. Criar as Views SQL

Execute o comando:

```bash
docker exec -it postgres-iot psql -U postgres -d iot_db
```

Depois cole o conteúdo do arquivo:

```
sql/views.sql
```

Para sair:

```bash
\q
```

---

### 🔹 7. Executar o dashboard

```bash
streamlit run src/dashboard.py
```

👉 O navegador abrirá automaticamente com os gráficos interativos.

---

## 📊 Views SQL Criadas

### 📌 1. avg_temp_por_dispositivo

Calcula a média de temperatura por dispositivo IoT.

### 📌 2. leituras_por_hora

Mostra a quantidade de leituras por hora do dia.

### 📌 3. temp_max_min_por_dia

Exibe a temperatura máxima e mínima por dia.

---

## 📈 Insights Possíveis

* Identificação de dispositivos com temperaturas anormais
* Padrões de uso ao longo do dia
* Variação térmica entre dias
* Monitoramento de comportamento dos sensores

---

## 📦 Fonte de Dados

Dataset disponível no Kaggle:

https://www.kaggle.com/datasets/atulanandjha/temperature-readings-iot-devices

---

## 🚀 Possíveis Melhorias

* Uso de Docker Compose
* Automação com Airflow
* Deploy em nuvem (AWS / Render)
* Criação de API com FastAPI

---

## 👨‍💻 Aplicação

Projeto desenvolvido para fins acadêmicos na disciplina de:

**Disruptive Architectures: IoT, Big Data e IA**

