# Code by Riinno, 2026

# -----------------------------------------------------------------------------------
# Importando libs

import random

# -----------------------------------------------------------------------------------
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



  # Métodos set
  @health.setter
  def health(self, value: int):
    if value <= 0:
      self.__health = 0
      # print(f"{self.name} morreu nesse ataque, pois a vida era 0 ou menor ({value})")
      return

    self.__health = value
    # print(f"Passou valor {value}")



  # Outros métodos
  def return_entity_info(self):
    info_string = f"Nome: {self.name}\n"
    info_string += f"Vida: {self.health}\n"
    info_string += f"Nivel: {self.level}\n"
    info_string += f"Força: {self.force}\n"

    return (info_string)


  def attack(self, atk_type: int, target: Entity):
    damage = 0
    dmg_rng = random.randint(-3, 15)

    if atk_type == 1:
      damage = (self.level * self.force) - dmg_rng
    elif atk_type == 2:
      damage = ((self.level * self.force) * 2) - dmg_rng

    if damage > 0:
      target.health -= damage
      print(f"{self.name} atacou {target.name} e causou {damage} de dano!\n")
    else:
      print(f"{self.name} tentou atacar {target.name} e errou! (0 de dano)\n")

# -----------------------------------------------------------------------------------