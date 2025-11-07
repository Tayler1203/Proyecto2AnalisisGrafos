from __future__ import annotations
from flask import Blueprint, request, jsonify
from Backend.nucleo import estado_grafo as G
from Backend.nucleo.algoritmos import voraz, montecarlo

api_bp = Blueprint("api", __name__)

@api_bp.post("/grafo/reset")
def api_grafo_reset():
    G.iniciar_estado()
    return jsonify({"ok": True})

@api_bp.post("/grafo/aleatorio")
def api_grafo_aleatorio():
    data = request.get_json(force=True)
    n = int(data.get("n", 20))
    p = float(data.get("p", 0.15))
    G.grafo_aleatorio(n, p)
    return jsonify({"ok": True, "metricas": G.tomar_metricas()})

@api_bp.post("/grafo/agregar-nodo")
def api_agregar_nodo():
    data = request.get_json(force=True)
    v = int(data["id"])
    G.agregar_nodo(v)
    return jsonify({"ok": True, "metricas": G.tomar_metricas()})

@api_bp.post("/grafo/agregar-arista")
def api_agregar_arista():
    data = request.get_json(force=True)
    u = int(data["u"]); v = int(data["v"])
    G.agregar_arista(u, v)
    return jsonify({"ok": True, "metricas": G.tomar_metricas()})

@api_bp.post("/grafo/asignar-color")
def api_asignar_color():
    data = request.get_json(force=True)
    v = int(data["v"])
    c = data.get("c", None)
    c = None if c is None else int(c)
    G.asignar_color(v, c)
    return jsonify({"ok": True, "metricas": G.tomar_metricas()})

@api_bp.get("/grafo/estado")
def api_estado():
    estado = {
        "adj": {int(k): list(v) for k, v in G.adj.items()},
        "color": {int(k): v for k, v in G.color.items()},
        "conflictos": list(map(list, G.conflictos)),
        "metricas": G.tomar_metricas(),
    }
    return jsonify(estado)

@api_bp.post("/run/voraz")
def api_run_voraz():
    data = request.get_json(force=True)
    k = int(data.get("k", 3))
    semilla = data.get("seed")
    res = voraz(k, semilla)
    return jsonify(res)

@api_bp.post("/run/montecarlo")
def api_run_montecarlo():
    data = request.get_json(force=True)
    k = int(data.get("k", 3))
    iters = int(data.get("iteraciones", 200))
    semilla = data.get("seed")
    res = montecarlo(k, iters, semilla)
    return jsonify(res)
