# Imagem base enxuta com Python
FROM python:3.12-slim

WORKDIR /app

# Instala as dependências primeiro (aproveita o cache de camadas)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código
COPY . .

EXPOSE 5000

# Em produção subimos o Flask com gunicorn (mais robusto que o servidor de dev).
# app:app  ->  arquivo app.py, objeto Flask chamado "app"
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app"]
