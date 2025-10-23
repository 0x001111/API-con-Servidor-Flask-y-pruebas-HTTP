from flask import Flask, request, jsonify, make_response
import os

app = Flask(__name__)

@app.get("/")
def root():
    return (
        "<!doctype html><html><head><meta charset='utf-8'><title>Flask OK</title></head>"
        "<body style='font-family:system-ui;line-height:1.4'>"
        "<h1>Servidor Flask en marcha ✅</h1>"
        "<p>Rutas disponibles:</p>"
        "<ul>"
        "<li>GET <code>/</code> — Esta página (HTML)</li>"
        "<li>GET <code>/saludo?nombre=María</code> — Devuelve saludo en texto</li>"
        "<li>GET <code>/api/datos</code> — Devuelve JSON de ejemplo</li>"
        "<li>POST <code>/api/echo</code> — Devuelve el JSON enviado dentro de <code>{'recibido': ...}</code></li>"
        "<li>GET <code>/api/privado</code> — Protegida con Basic Auth (admin/secret)</li>"
        "</ul>"
        "</body></html>"
    ), 200, {"Content-Type": "text/html; charset=utf-8"}

@app.get("/saludo")
def saludo():
    nombre = request.args.get("nombre", "mundo")
    return f"Hola, {nombre}!", 200, {"Content-Type": "text/plain; charset=utf-8"}

@app.get("/api/datos")
def api_datos():
    datos = {
        "curso": "Despliegues",
        "unidad": 7,
        "stack": ["HTTP", "Flask", "Bruno"],
        "ok": True,
    }
    return jsonify(datos)

@app.post("/api/echo")
def api_echo():
    payload = request.get_json(silent=True)
    if payload is None:
        return jsonify(error="Se esperaba JSON. Revisa 'Content‑Type: application/json' y el cuerpo."), 400
    return jsonify(recibido=payload)

@app.get("/api/privado")
def api_privado():
    auth = request.authorization
    if not auth or not (auth.username == "admin" and auth.password == "secret"):
        resp = make_response(jsonify(error="No autorizado"), 401)
        resp.headers["WWW-Authenticate"] = 'Basic realm="Acceso Privado"'
        return resp
    return jsonify(mensaje="Contenido privado para admin")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    host = os.environ.get("HOST", "0.0.0.0")
    app.run(host=host, port=port, debug=True)