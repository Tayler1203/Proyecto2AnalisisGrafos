from flask import Flask, render_template
from rutas.api import api_bp
from Backend.nucleo.estado_grafo import iniciar_estado

app = Flask(
    __name__,
    template_folder="../Frontend/templates",
    static_folder="../Frontend/static"
)

iniciar_estado()

app.register_blueprint(api_bp, url_prefix="/api")

@app.get("/")
def inicio():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
