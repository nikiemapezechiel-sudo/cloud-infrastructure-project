
import os
import time

import psycopg
from flask import Flask, jsonify

app = Flask(__name__)

def get_db_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST", "database"),
        port=os.getenv("DB_PORT", "5432"),
        dbname=os.getenv("POSTGRES_DB", "cloud_database"),
        user=os.getenv("POSTGRES_USER", "cloud_user"),
        password=os.getenv("POSTGRES_PASSWORD")
    )

@app.route("/")
def accueil():
    return jsonify({
        "message": "Bienvenue sur notre infrastructure Docker Compose !",
        "status": "success"
    })

@app.route("/health")
def health():
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT 1;")
                cur.fetchone()

        return jsonify({
            "application": "healthy",
            "database": "healthy",
            "status": "healthy"
        })

    except Exception:
        return jsonify({
            "application": "healthy",
            "database": "unavailable",
            "status": "unhealthy"
        }), 503

@app.route("/db-test")
def db_test():
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT version();")
                version = cur.fetchone()[0]

        return jsonify({
            "status": "success",
            "database": "PostgreSQL",
            "version": version
        })

    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
