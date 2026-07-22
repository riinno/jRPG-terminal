# Code by Riinno, 2026

# -------------------------------------------
# Super classe que abrange entidades do jogo
# (Héroi, Inimigos)

class Entity():

  # Atributos
  def __init__(self, nome, vida, nivel):
    self.__nome
    self.__vida
    self.__nivel

  # Métodos get
  @property
  def nome(self):
    return self.__nome

  @property
  def vida(self):
    return self.__vida

  @property
  def nivel(self):
    return self.__nivel

# -------------------------------------------