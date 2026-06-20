"""
comparador.py — Lógica de comparación y búsqueda de tarifas.

Provee funciones puras para comparar tarifas entre especialidades,
calcular posicionamiento relativo de una tarifa dada y exportar a CSV.
"""

from __future__ import annotations

import csv
import io
from dataclasses import asdict

from tarifas_co.datos import TARIFAS_2024, RangoTarifa


def buscar(
    texto: str = "",
    categoria: str | None = None,
    nivel: str | None = None,
) -> list[RangoTarifa]:
    """Filtra el dataset según texto libre, categoría y/o nivel.

    Los filtros se aplican con AND. El texto libre se busca en
    ``especialidad`` (insensible a mayúsculas).

    Parámetros
    ----------
    texto : str
        Fragmento de texto a buscar en el nombre de la especialidad.
    categoria : str | None
        Categoría exacta (e.g. ``"Tecnología"``). Si es None no filtra.
    nivel : str | None
        Nivel exacto (``"Junior"``, ``"Mid"``, ``"Senior"``). Si es None no filtra.

    Retorna
    -------
    list[RangoTarifa]
        Rangos que cumplen todos los filtros activos.
    """
    resultado = TARIFAS_2024
    if texto:
        texto_lower = texto.lower()
        resultado = [t for t in resultado if texto_lower in t.especialidad.lower()]
    if categoria:
        resultado = [t for t in resultado if t.categoria == categoria]
    if nivel:
        resultado = [t for t in resultado if t.nivel == nivel]
    return resultado


def posicion_relativa(tarifa_hora_cop: float, especialidad: str, nivel: str) -> str:
    """Indica si una tarifa por hora está por debajo, dentro o sobre el rango.

    Parámetros
    ----------
    tarifa_hora_cop : float
        Tarifa a evaluar (COP/hora).
    especialidad : str
        Especialidad exacta según el dataset.
    nivel : str
        Nivel de experiencia.

    Retorna
    -------
    str
        ``"bajo_rango"``, ``"en_rango"`` o ``"sobre_rango"``.
        ``"sin_referencia"`` si no se encuentra la combinación en el dataset.
    """
    coincidencias = [
        t for t in TARIFAS_2024
        if t.especialidad == especialidad and t.nivel == nivel
    ]
    if not coincidencias:
        return "sin_referencia"
    ref = coincidencias[0]
    if tarifa_hora_cop < ref.tarifa_hora_min_cop:
        return "bajo_rango"
    if tarifa_hora_cop > ref.tarifa_hora_max_cop:
        return "sobre_rango"
    return "en_rango"


def a_csv(rangos: list[RangoTarifa] | None = None) -> str:
    """Serializa el dataset (o un subconjunto) a texto CSV.

    Parámetros
    ----------
    rangos : list[RangoTarifa] | None
        Si es None, exporta el dataset completo.

    Retorna
    -------
    str
        Contenido CSV con encabezados.
    """
    filas = rangos if rangos is not None else TARIFAS_2024
    buf = io.StringIO()
    if not filas:
        return ""
    writer = csv.DictWriter(
        buf,
        fieldnames=list(asdict(filas[0]).keys()),
        lineterminator="\n",
    )
    writer.writeheader()
    for r in filas:
        writer.writerow(asdict(r))
    return buf.getvalue()
