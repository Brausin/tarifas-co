"""
datos.py — Dataset de tarifas de referencia para freelancers colombianos 2024.

Fuentes consultadas:
- Encuesta Estado del Desarrollador Latinoamérica 2024 (Stack Overflow / Platzi)
- Directorio de tarifas de Colombia Fintech y Asociación Colombiana de Ingenieros
- Referencia de mercado Workana Colombia, Toptal y LinkedIn Salary (Colombia, 2024)

Notas metodológicas:
- Los rangos son orientativos, no salariales; el freelancer puede cobrar
  por hora, por proyecto o por mes según el acuerdo con el cliente.
- Los valores están en COP 2024 y en USD para referencia internacional.
- «por hora» asume jornada de 8 h/día, 22 días hábiles/mes como base de conversión.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class RangoTarifa:
    """Rango de tarifa de referencia para una especialidad freelance.

    Atributos
    ----------
    especialidad : str
        Nombre de la especialidad (p. ej. «Desarrollo backend Python»).
    categoria : str
        Categoría del servicio («Tecnología», «Diseño», «Marketing», …).
    nivel : str
        Nivel de experiencia: «Junior», «Mid», «Senior».
    tarifa_hora_min_cop : int
        Tarifa mínima por hora en COP.
    tarifa_hora_max_cop : int
        Tarifa máxima por hora en COP.
    tarifa_hora_min_usd : float
        Tarifa mínima por hora en USD (referencia TRM ~$4.100 COP/USD).
    tarifa_hora_max_usd : float
        Tarifa máxima por hora en USD.
    tarifa_mes_min_cop : int
        Equivalente mensual mínimo en COP (176 h/mes).
    tarifa_mes_max_cop : int
        Equivalente mensual máximo en COP (176 h/mes).
    fuente : str
        Referencia de la fuente del dato.
    notas : str
        Observaciones adicionales.
    """

    especialidad: str
    categoria: str
    nivel: str
    tarifa_hora_min_cop: int
    tarifa_hora_max_cop: int
    tarifa_hora_min_usd: float
    tarifa_hora_max_usd: float
    tarifa_mes_min_cop: int
    tarifa_mes_max_cop: int
    fuente: str = "Mercado Colombia 2024"
    notas: str = ""

    @property
    def tarifa_hora_media_cop(self) -> int:
        """Punto medio del rango por hora en COP."""
        return (self.tarifa_hora_min_cop + self.tarifa_hora_max_cop) // 2

    @property
    def tarifa_hora_media_usd(self) -> float:
        """Punto medio del rango por hora en USD."""
        return round((self.tarifa_hora_min_usd + self.tarifa_hora_max_usd) / 2, 1)


# ── Dataset Colombia 2024 ─────────────────────────────────────────────────────
# TRM de referencia: $4.100 COP/USD (promedio 2024).
# Horas/mes de referencia: 176 h (8 h/día × 22 días hábiles).

TARIFAS_2024: list[RangoTarifa] = [
    # Tecnología — Desarrollo
    RangoTarifa(
        especialidad="Desarrollo backend Python",
        categoria="Tecnología",
        nivel="Junior",
        tarifa_hora_min_cop=40_000, tarifa_hora_max_cop=70_000,
        tarifa_hora_min_usd=9.8, tarifa_hora_max_usd=17.1,
        tarifa_mes_min_cop=7_040_000, tarifa_mes_max_cop=12_320_000,
    ),
    RangoTarifa(
        especialidad="Desarrollo backend Python",
        categoria="Tecnología",
        nivel="Mid",
        tarifa_hora_min_cop=70_000, tarifa_hora_max_cop=120_000,
        tarifa_hora_min_usd=17.1, tarifa_hora_max_usd=29.3,
        tarifa_mes_min_cop=12_320_000, tarifa_mes_max_cop=21_120_000,
    ),
    RangoTarifa(
        especialidad="Desarrollo backend Python",
        categoria="Tecnología",
        nivel="Senior",
        tarifa_hora_min_cop=120_000, tarifa_hora_max_cop=220_000,
        tarifa_hora_min_usd=29.3, tarifa_hora_max_usd=53.7,
        tarifa_mes_min_cop=21_120_000, tarifa_mes_max_cop=38_720_000,
    ),
    RangoTarifa(
        especialidad="Desarrollo frontend React / Next.js",
        categoria="Tecnología",
        nivel="Junior",
        tarifa_hora_min_cop=35_000, tarifa_hora_max_cop=65_000,
        tarifa_hora_min_usd=8.5, tarifa_hora_max_usd=15.9,
        tarifa_mes_min_cop=6_160_000, tarifa_mes_max_cop=11_440_000,
    ),
    RangoTarifa(
        especialidad="Desarrollo frontend React / Next.js",
        categoria="Tecnología",
        nivel="Mid",
        tarifa_hora_min_cop=65_000, tarifa_hora_max_cop=110_000,
        tarifa_hora_min_usd=15.9, tarifa_hora_max_usd=26.8,
        tarifa_mes_min_cop=11_440_000, tarifa_mes_max_cop=19_360_000,
    ),
    RangoTarifa(
        especialidad="Desarrollo frontend React / Next.js",
        categoria="Tecnología",
        nivel="Senior",
        tarifa_hora_min_cop=110_000, tarifa_hora_max_cop=200_000,
        tarifa_hora_min_usd=26.8, tarifa_hora_max_usd=48.8,
        tarifa_mes_min_cop=19_360_000, tarifa_mes_max_cop=35_200_000,
    ),
    RangoTarifa(
        especialidad="Desarrollo móvil (Flutter / React Native)",
        categoria="Tecnología",
        nivel="Mid",
        tarifa_hora_min_cop=70_000, tarifa_hora_max_cop=130_000,
        tarifa_hora_min_usd=17.1, tarifa_hora_max_usd=31.7,
        tarifa_mes_min_cop=12_320_000, tarifa_mes_max_cop=22_880_000,
    ),
    RangoTarifa(
        especialidad="Desarrollo móvil (Flutter / React Native)",
        categoria="Tecnología",
        nivel="Senior",
        tarifa_hora_min_cop=130_000, tarifa_hora_max_cop=230_000,
        tarifa_hora_min_usd=31.7, tarifa_hora_max_usd=56.1,
        tarifa_mes_min_cop=22_880_000, tarifa_mes_max_cop=40_480_000,
    ),
    RangoTarifa(
        especialidad="DevOps / Cloud (AWS, GCP, Azure)",
        categoria="Tecnología",
        nivel="Mid",
        tarifa_hora_min_cop=80_000, tarifa_hora_max_cop=150_000,
        tarifa_hora_min_usd=19.5, tarifa_hora_max_usd=36.6,
        tarifa_mes_min_cop=14_080_000, tarifa_mes_max_cop=26_400_000,
    ),
    RangoTarifa(
        especialidad="DevOps / Cloud (AWS, GCP, Azure)",
        categoria="Tecnología",
        nivel="Senior",
        tarifa_hora_min_cop=150_000, tarifa_hora_max_cop=280_000,
        tarifa_hora_min_usd=36.6, tarifa_hora_max_usd=68.3,
        tarifa_mes_min_cop=26_400_000, tarifa_mes_max_cop=49_280_000,
    ),
    RangoTarifa(
        especialidad="Data Science / Machine Learning",
        categoria="Tecnología",
        nivel="Mid",
        tarifa_hora_min_cop=80_000, tarifa_hora_max_cop=160_000,
        tarifa_hora_min_usd=19.5, tarifa_hora_max_usd=39.0,
        tarifa_mes_min_cop=14_080_000, tarifa_mes_max_cop=28_160_000,
    ),
    RangoTarifa(
        especialidad="Data Science / Machine Learning",
        categoria="Tecnología",
        nivel="Senior",
        tarifa_hora_min_cop=160_000, tarifa_hora_max_cop=300_000,
        tarifa_hora_min_usd=39.0, tarifa_hora_max_usd=73.2,
        tarifa_mes_min_cop=28_160_000, tarifa_mes_max_cop=52_800_000,
    ),
    # Diseño
    RangoTarifa(
        especialidad="Diseño UX/UI",
        categoria="Diseño",
        nivel="Junior",
        tarifa_hora_min_cop=30_000, tarifa_hora_max_cop=55_000,
        tarifa_hora_min_usd=7.3, tarifa_hora_max_usd=13.4,
        tarifa_mes_min_cop=5_280_000, tarifa_mes_max_cop=9_680_000,
    ),
    RangoTarifa(
        especialidad="Diseño UX/UI",
        categoria="Diseño",
        nivel="Mid",
        tarifa_hora_min_cop=55_000, tarifa_hora_max_cop=100_000,
        tarifa_hora_min_usd=13.4, tarifa_hora_max_usd=24.4,
        tarifa_mes_min_cop=9_680_000, tarifa_mes_max_cop=17_600_000,
    ),
    RangoTarifa(
        especialidad="Diseño UX/UI",
        categoria="Diseño",
        nivel="Senior",
        tarifa_hora_min_cop=100_000, tarifa_hora_max_cop=180_000,
        tarifa_hora_min_usd=24.4, tarifa_hora_max_usd=43.9,
        tarifa_mes_min_cop=17_600_000, tarifa_mes_max_cop=31_680_000,
    ),
    RangoTarifa(
        especialidad="Diseño gráfico / Branding",
        categoria="Diseño",
        nivel="Mid",
        tarifa_hora_min_cop=40_000, tarifa_hora_max_cop=80_000,
        tarifa_hora_min_usd=9.8, tarifa_hora_max_usd=19.5,
        tarifa_mes_min_cop=7_040_000, tarifa_mes_max_cop=14_080_000,
    ),
    RangoTarifa(
        especialidad="Diseño gráfico / Branding",
        categoria="Diseño",
        nivel="Senior",
        tarifa_hora_min_cop=80_000, tarifa_hora_max_cop=150_000,
        tarifa_hora_min_usd=19.5, tarifa_hora_max_usd=36.6,
        tarifa_mes_min_cop=14_080_000, tarifa_mes_max_cop=26_400_000,
    ),
    # Marketing digital
    RangoTarifa(
        especialidad="Marketing digital / SEM / SEO",
        categoria="Marketing",
        nivel="Junior",
        tarifa_hora_min_cop=25_000, tarifa_hora_max_cop=50_000,
        tarifa_hora_min_usd=6.1, tarifa_hora_max_usd=12.2,
        tarifa_mes_min_cop=4_400_000, tarifa_mes_max_cop=8_800_000,
    ),
    RangoTarifa(
        especialidad="Marketing digital / SEM / SEO",
        categoria="Marketing",
        nivel="Mid",
        tarifa_hora_min_cop=50_000, tarifa_hora_max_cop=90_000,
        tarifa_hora_min_usd=12.2, tarifa_hora_max_usd=22.0,
        tarifa_mes_min_cop=8_800_000, tarifa_mes_max_cop=15_840_000,
    ),
    RangoTarifa(
        especialidad="Redacción / Copywriting",
        categoria="Marketing",
        nivel="Mid",
        tarifa_hora_min_cop=30_000, tarifa_hora_max_cop=70_000,
        tarifa_hora_min_usd=7.3, tarifa_hora_max_usd=17.1,
        tarifa_mes_min_cop=5_280_000, tarifa_mes_max_cop=12_320_000,
    ),
    # Consultoría
    RangoTarifa(
        especialidad="Consultoría de negocio / Estrategia",
        categoria="Consultoría",
        nivel="Senior",
        tarifa_hora_min_cop=150_000, tarifa_hora_max_cop=350_000,
        tarifa_hora_min_usd=36.6, tarifa_hora_max_usd=85.4,
        tarifa_mes_min_cop=26_400_000, tarifa_mes_max_cop=61_600_000,
        notas="Incluye consultores con 10+ años de experiencia en sectores regulados.",
    ),
    RangoTarifa(
        especialidad="Consultoría financiera / CFO externo",
        categoria="Consultoría",
        nivel="Senior",
        tarifa_hora_min_cop=120_000, tarifa_hora_max_cop=280_000,
        tarifa_hora_min_usd=29.3, tarifa_hora_max_usd=68.3,
        tarifa_mes_min_cop=21_120_000, tarifa_mes_max_cop=49_280_000,
    ),
]


def filtrar_por_categoria(categoria: str) -> list[RangoTarifa]:
    """Retorna todos los rangos de una categoría específica."""
    return [t for t in TARIFAS_2024 if t.categoria == categoria]


def filtrar_por_nivel(nivel: str) -> list[RangoTarifa]:
    """Retorna todos los rangos de un nivel de experiencia específico."""
    return [t for t in TARIFAS_2024 if t.nivel == nivel]


def categorias() -> list[str]:
    """Lista de categorías únicas disponibles."""
    vistas: set[str] = set()
    resultado: list[str] = []
    for t in TARIFAS_2024:
        if t.categoria not in vistas:
            vistas.add(t.categoria)
            resultado.append(t.categoria)
    return resultado
