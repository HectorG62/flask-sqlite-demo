from flask import Flask, render_template
from db import get_db_connection

app = Flask(__name__)

@app.route('/')
def index():
    conn = get_db_connection()

    productos = conn.execute(
        'SELECT * FROM productos'
    ).fetchall()

    conn.close()

    return render_template(
        'index.html',
        productos=productos
    )

if __name__ == "__main__":
    app.run()
