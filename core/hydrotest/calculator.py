class HydroTestCalculator:

    @staticmethod
    def calculate(
            working_pressure: float,
            factor: float = 1.25
    ) -> float:

        return working_pressure * factor