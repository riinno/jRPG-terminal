# Code by Riinno, 2026

# ---------------------------------------------------------------------------
# Importando libs

from models.entity import Entity

# ---------------------------------------------------------------------------

class Enemy(Entity):

  # Atributos
  def __init__(self, name: str, health: int, level: int, element:str):
    super().__init__(name, health, level)
    self.__element = element

  # Métodos get
  @property
  def element(self):
    return self.__element

  # Outros métodos
  def return_entity_info(self):
    return f"{super().return_entity_info()}" + f"Elemento: {self.element}\n"

# ---------------------------------------------------------------------------
