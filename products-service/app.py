import os
import psycopg2
from psycopg2.extras import RealDictCursor
from flask import Flask, request, jsonify

app = Flask(__name__)


def get_connection():
    """Abre uma conexão com o Postgres usando variáveis de ambiente."""
    return psycopg2.connect(
        host=os.environ.get("DB_HOST", "db"),
        port=os.environ.get("DB_PORT", 5432),
        user=os.environ.get("DB_USER", "admin"),
        password=os.environ.get("DB_PASSWORD", "admin123"),
        dbname=os.environ.get("DB_NAME", "productsdb"),
    )


@app.route("/health")
def health():
    return jsonify(status="ok", service="products")


@app.route("/", methods=["GET"])
def list_products():
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM products ORDER BY id")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify(rows)


@app.route("/<int:product_id>", methods=["GET"])
def get_product(product_id):
    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute("SELECT * FROM products WHERE id = %s", (product_id,))
    row = cur.fetchone()
    cur.close()
    conn.close()
    if row is None:
        return jsonify(error="Produto não encontrado"), 404
    return jsonify(row)


@app.route("/", methods=["POST"])
def create_product():
    data = request.get_json(silent=True) or {}
    name = data.get("name")
    price = data.get("price")
    if not name or price is None:
        return jsonify(error='Os campos "name" e "price" são obrigatórios'), 400

    conn = get_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        "INSERT INTO products (name, price) VALUES (%s, %s) RETURNING *",
        (name, price),
    )
    new_product = cur.fetchone()
    conn.commit()
    cur.close()
    conn.close()
    return jsonify(new_product), 201


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
