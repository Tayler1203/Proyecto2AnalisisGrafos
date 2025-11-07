from __future__ import annotations
from typing import Dict, Set, Tuple, Optional
import random

adj: Dict[int, Set[int]] = {}
color: Dict[int, Optional[int]] = {}
colores_vecinos: Dict[int, Set[int]] = {}
sin_conflicto: Dict[int, bool] = {}
vecinos_coloreados: Dict[int, int] = {}
por_color: Dict[int, Set[int]] = {}
conflictos: Set[Tuple[int, int]] = set()
historial: list = []

def iniciar_estado():
    global adj, color, colores_vecinos, sin_conflicto
    global vecinos_coloreados, por_color, conflictos, historial
    adj = {}
    color = {}
    colores_vecinos = {}
    sin_conflicto = {}
    vecinos_coloreados = {}
    por_color = {}
    conflictos = set()
    historial = []

def agregar_nodo(v: int):
    if v in adj: return
    adj[v] = set()
    color[v] = None
    colores_vecinos[v] = set()
    sin_conflicto[v] = True
    vecinos_coloreados[v] = 0

def agregar_arista(u: int, v: int):
    if u == v: return
    agregar_nodo(u); agregar_nodo(v)
    if v not in adj[u]:
        adj[u].add(v); adj[v].add(u)
        if color[v] is not None:
            colores_vecinos[u].add(color[v]); vecinos_coloreados[u] += 1
        if color[u] is not None:
            colores_vecinos[v].add(color[u]); vecinos_coloreados[v] += 1
        _recalcular_conflicto_par(u, v)

def _recalcular_conflicto_par(u: int, v: int):
    par = (u, v) if u < v else (v, u)
    cu, cv = color[u], color[v]
    if cu is not None and cv is not None and cu == cv:
        conflictos.add(par)
    else:
        conflictos.discard(par)
    sin_conflicto[u] = _nodo_sin_conflicto(u)
    sin_conflicto[v] = _nodo_sin_conflicto(v)

def _nodo_sin_conflicto(v: int) -> bool:
    c = color[v]
    if c is None: return True
    for u in adj[v]:
        if color[u] == c:
            return False
    return True

def asignar_color(v: int, c: Optional[int]):
    viejo = color[v]
    if viejo is not None:
        por_color.get(viejo, set()).discard(v)
    color[v] = c
    for u in adj[v]:
        if viejo is not None:
            colores_vecinos[u].discard(viejo)
        if c is not None:
            colores_vecinos[u].add(c)
        vecinos_coloreados[u] = sum(1 for x in adj[u] if color[x] is not None)
        _recalcular_conflicto_par(u, v)
    if c is not None:
        por_color.setdefault(c, set()).add(v)
    sin_conflicto[v] = _nodo_sin_conflicto(v)

def limpiar_colores():
    global por_color, conflictos
    for v in color.keys():
        color[v] = None
        colores_vecinos[v].clear()
        sin_conflicto[v] = True
        vecinos_coloreados[v] = 0
    por_color = {}
    conflictos = set()

def contar_conflictos() -> int:
    return len(conflictos)

def tomar_metricas(extra: dict | None = None) -> dict:
    base = {
        "nodos": len(adj),
        "aristas": sum(len(s) for s in adj.values()) // 2,
        "coloreados": sum(1 for v in color if color[v] is not None),
        "conflictos": contar_conflictos(),
    }
    if extra: base.update(extra)
    return base

def grafo_aleatorio(n: int, p: float):
    iniciar_estado()
    for i in range(n): agregar_nodo(i)
    for i in range(n):
        for j in range(i+1, n):
            if random.random() < p:
                agregar_arista(i, j)
