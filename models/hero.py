# Code by Riinno, 2026

# ----------------------------------------------------------------------------------
# Importando libs

from models.entity import Entity

# ----------------------------------------------------------------------------------

class Hero(Entity):

  # Atributos
  def __init__(self, name: str, health: int, level: int, special: str):
    super().__init__(name, health, level)
    self.__special = special

  # Métodos get
  @property
  def special(self):
    return self.__special

  # Outros métodos
  def return_entity_info(self):
    return f"{super().return_entity_info()}" + f"Ataque especial: {self.special}\n"

# ----------------------------------------------------------------------------------