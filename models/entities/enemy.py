# Code by Riinno, 2026

# -----------------------------------------------------------------------------
# Importando libs

from models.entities.entity import Entity

# -----------------------------------------------------------------------------

class Enemy(Entity):

  # Atributos
  def __init__(self, name: str, health: int, level: int, force: int, element:str):
    super().__init__(name, health, level, force)
    self.__element = element



  # Métodos get
  @property
  def element(self):
    return self.__element



  # Outros métodos
  def return_entity_info(self):
    return f"{super().return_entity_info()}" + f"Elemento: {self.element}"



  # Métodos de classe
  @classmethod
  def create_enemy(cls, infos: str) -> Enemy:
    """ Cria inimigo com base numa string
        do tipo '<name>,<health>,<level>,<force>,<element>' """

    name, health, level, force, element = infos.split(",")
    new_enemy = Enemy(
      name=name,
      health=int(health),
      level=int(level),
      force=int(force),
      element=element
    )

    return new_enemy

# -----------------------------------------------------------------------------
