# Code by Riinno, 2026

# -------------------------------------------------------
# Super classe que abrange entidades do jogo
# (Héroi, Inimigos)

class Entity():

  # Atributos
  def __init__(self, name: str, health: int, level: int, force: int):
    self.__name = name
    self.__health = health
    self.__level = level
    self.__force = force



  # Métodos get
  @property
  def name(self):
    return self.__name

  @property
  def health(self):
    return self.__health

  @property
  def level(self):
    return self.__level

  @property
  def force(self):
    return self.__force



  # Outros métodos
  def return_entity_info(self):
    info_string = f"Nome: {self.name}\n"
    info_string += f"Vida: {self.health}\n"
    info_string += f"Nivel: {self.level}\n"

    return (info_string)

# -------------------------------------------------------