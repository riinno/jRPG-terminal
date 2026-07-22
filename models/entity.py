# Code by Riinno, 2026

# -------------------------------------------------------
# Super classe que abrange entidades do jogo
# (Héroi, Inimigos)

class Entity():

  # Atributos
  def __init__(self, name: str, health: int, level: int):
    self.__name = name
    self.__health = health
    self.__level = level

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


  # Outros métodos
  def return_entity_info(self):
    info_string = f"{self.name}\n"
    info_string = info_string + f"{self.health}\n"
    info_string = info_string + f"{self.level}"

    return (info_string)

# -------------------------------------------------------