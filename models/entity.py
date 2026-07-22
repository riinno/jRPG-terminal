# Code by Riinno, 2026

# -------------------------------------------
# Super classe que abrange entidades do jogo
# (Héroi, Inimigos)

class Entity():

  # Atributos
  def __init__(self, name, health, level):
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

# -------------------------------------------