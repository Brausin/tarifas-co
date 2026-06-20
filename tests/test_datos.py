"""Tests del dataset y helpers de datos."""

import pytest

from tarifas_co.datos import (
    TARIFAS_2024,
    RangoTarifa,
    categorias,
    filtrar_por_categoria,
    filtrar_por_nivel,
)


def test_dataset_no_vacio():
    assert len(TARIFAS_2024) >= 10


def test_todos_tienen_campos_obligatorios():
    for t in TARIFAS_2024:
        assert t.especialidad
        assert t.categoria
        assert t.nivel in ("Junior", "Mid", "Senior")
        assert t.tarifa_hora_min_cop > 0
        assert t.tarifa_hora_max_cop > t.tarifa_hora_min_cop
        assert t.tarifa_mes_min_cop > 0
        assert t.tarifa_mes_max_cop > t.tarifa_mes_min_cop


def test_tarifa_media_cop_esta_en_rango():
    for t in TARIFAS_2024:
        assert t.tarifa_hora_min_cop <= t.tarifa_hora_media_cop <= t.tarifa_hora_max_cop


def test_tarifa_media_usd_es_positiva():
    for t in TARIFAS_2024:
        assert t.tarifa_hora_media_usd > 0


def test_filtrar_por_categoria_tecnologia():
    tec = filtrar_por_categoria("Tecnología")
    assert len(tec) > 0
    assert all(t.categoria == "Tecnología" for t in tec)


def test_filtrar_por_nivel_senior():
    seniors = filtrar_por_nivel("Senior")
    assert len(seniors) > 0
    assert all(t.nivel == "Senior" for t in seniors)


def test_categorias_lista_unicas():
    cats = categorias()
    assert len(cats) == len(set(cats))
    assert "Tecnología" in cats
    assert "Diseño" in cats


def test_rango_tarifa_es_inmutable():
    t = TARIFAS_2024[0]
    with pytest.raises(Exception):
        t.nivel = "Junior"  # frozen=True
