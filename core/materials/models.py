"""
=====================================================================
МОДЕЛИ МАТЕРИАЛОВ (DOMAIN LAYER)
=====================================================================

Чистые инженерные объекты без Qt и без БД.
=====================================================================
"""

from dataclasses import dataclass, field
from typing import List, Optional


# ================================================================
# ТОЧКА ТЕМПЕРАТУРНОЙ ЗАВИСИМОСТИ
# ================================================================
@dataclass
class MaterialPropertyPoint:
    temperature: float  # °C

    yield_strength: float        # σy
    ultimate_strength: float     # σu
    young_modulus: float         # E
    poisson_ratio: float         # ν
    thermal_expansion: float     # α


# ================================================================
# МАТЕРИАЛ
# ================================================================
@dataclass
class Material:
    id: Optional[int]
    name: str
    standard: str = ""
    notes: str = ""

    # ВАЖНО: безопасный default list
    properties: List[MaterialPropertyPoint] = field(default_factory=list)