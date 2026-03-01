import os

import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)

# Доступы для подключения к БД
DB_HOST = "postgres"
DB_PORT = 5432
DB_NAME = "appdb"
DB_USER = "appuser"
DB_PASSWORD = "apppassword"


def get_db_connection():
    """Создаёт подключение к PostgreSQL."""
    return psycopg2.connect(
        host=DB_HOST,
        port=DB_PORT,
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    )


@app.route("/users", methods=["GET"])
@app.route("/", methods=["GET"])
def users():
    """Возвращает список пользователей в формате JSON."""
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM users")
        columns = [desc[0] for desc in cur.description]
        rows = cur.fetchall()
        cur.close()
        conn.close()

        result = []
        for row in rows:
            item = {}
            for col, val in zip(columns, row):
                if hasattr(val, "isoformat"):
                    item[col] = val.isoformat()
                else:
                    item[col] = val
            result.append(item)

        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/health", methods=["GET"])
def health():
    """Проверка работоспособности сервиса."""
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
