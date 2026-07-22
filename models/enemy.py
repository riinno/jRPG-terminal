# Code by Riinno, 2026

# ---------------------------------------------------------------------
# Importando libs

from models.entity import Entity

# ---------------------------------------------------------------------

class Enemy(Entity):

  # Atributos
  def __init__(self, name: str, health: int, level: int, element:str):
    super().__init__(name, health, level)
    self.__element = element

  # Métodos get
  @property
  def element(self):
    return self.__element

# ---------------------------------------------------------------------
