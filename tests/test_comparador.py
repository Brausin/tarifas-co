"""Tests del módulo comparador."""

import pytest

from tarifas_co.comparador import buscar, posicion_relativa, a_csv
from tarifas_co.datos import TARIFAS_2024


def test_buscar_sin_filtros_devuelve_todo():
    assert buscar() == TARIFAS_2024


def test_buscar_por_texto():
    resultados = buscar(texto="python")
    assert len(resultados) > 0
    assert all("python" in r.especialidad.lower() for r in resultados)


def test_buscar_por_categoria():
    resultados = buscar(categoria="Diseño")
    assert all(r.categoria == "Diseño" for r in resultados)


def test_buscar_por_nivel():
    resultados = buscar(nivel="Senior")
    assert all(r.nivel == "Senior" for r in resultados)


def test_buscar_combinado():
    resultados = buscar(texto="backend", nivel="Senior")
    assert all(r.nivel == "Senior" for r in resultados)
    assert all("backend" in r.especialidad.lower() for r in resultados)


def test_buscar_sin_resultados():
    assert buscar(texto="xyzabc123") == []


def test_posicion_relativa_en_rango():
    ref = TARIFAS_2024[0]
    media = ref.tarifa_hora_media_cop
    assert posicion_relativa(media, ref.especialidad, ref.nivel) == "en_rango"


def test_posicion_relativa_bajo():
    ref = TARIFAS_2024[0]
    assert posicion_relativa(1_000, ref.especialidad, ref.nivel) == "bajo_rango"


def test_posicion_relativa_sobre():
    ref = TARIFAS_2024[0]
    assert posicion_relativa(10_000_000, ref.especialidad, ref.nivel) == "sobre_rango"


def test_posicion_relativa_sin_referencia():
    assert posicion_relativa(100_000, "Especialidad Inexistente", "Senior") == "sin_referencia"


def test_a_csv_contiene_cabeceras():
    csv = a_csv()
    assert "especialidad" in csv
    assert "tarifa_hora_min_cop" in csv


def test_a_csv_tiene_filas():
    csv = a_csv()
    lineas = [l for l in csv.splitlines() if l.strip()]
    assert len(lineas) == len(TARIFAS_2024) + 1  # +1 por cabecera


def test_a_csv_subconjunto():
    subset = buscar(nivel="Senior")
    csv = a_csv(subset)
    lineas = [l for l in csv.splitlines() if l.strip()]
    assert len(lineas) == len(subset) + 1


def test_a_csv_vacio():
    assert a_csv([]) == ""
