from dataclasses import dataclass


@dataclass
class Material:

    name: str

    temperature: float

    allowable_stress: float

    yield_strength: float

    ultimate_strength: float

    elastic_modulus: float

    thermal_expansion: float = 0.0

    poisson_ratio: float = 0.3