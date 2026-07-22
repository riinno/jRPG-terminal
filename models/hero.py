# Code by Riinno, 2026

# -------------------------------------------------
# Importando libs

from entity import Entity

# -------------------------------------------------

class Hero(Entity):

  # Atributos
  def __init__(self, name, health, level, special):
    super().__init__(name, health, level)
    self.__special = special

  # Métodos get
  @property
  def special(self):
    return self.__special

# -------------------------------------------------