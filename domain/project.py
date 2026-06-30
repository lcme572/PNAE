from domain.project_material import ProjectMaterial

class Project:

    def __init__(self):

        # ============================
        # ОБЩИЕ ДАННЫЕ ПРОЕКТА
        # ============================
        self.name = "Новый проект"
        self.author = ""
        self.organization = ""
        self.description = ""

        # ============================
        # РАСЧЁТНЫЕ ПАРАМЕТРЫ
        # ============================

        # Рабочее давление (МПа)
        self.operating_pressure = 0.0

        # Рабочая температура (°C)
        self.operating_temperature = 20.0

        # Температура гидроиспытаний (°C)
        self.hydrotest_temperature = 20.0
        
        # ====================================
        # МАТЕРИАЛЫ ПРОЕКТА
        # ====================================

        self.materials = []
        
        # ============================
        # ДАЛЬНЕЙШЕЕ РАСШИРЕНИЕ
        # ============================
        self.calculations = {}
        self.metadata = {}