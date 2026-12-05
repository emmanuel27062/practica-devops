
import os
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="es">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Mi primera aplicación DevOps</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background-color: #f0f2f5;
                text-align: center;
                padding: 100px 20px;
            }
            .contenedor {
                background: white;
                padding: 40px;
                border-radius: 15px;
                max-width: 600px;
                margin: auto;
            }
            h1 {
                color: #2563eb;
            }
        </style>
    </head>
    <body>
        <div class="contenedor">
            <h1>¡Hola Mundo!</h1>
            <p>Mi primera aplicación web utilizando Python y Flask.</p>
            <p>Práctica del ciclo completo de DevOps - ITLA.</p>
            <p>Desplegada automáticamente con GitHub Actions.</p>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5001))
    app.run(host="0.0.0.0", port=port)
