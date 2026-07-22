# Code by Riinno, 2026

# ---------------------------------------------------------------------------------------
# Importando libs

import random

from models.entities.hero import Hero
from models.entities.enemy import Enemy

# ---------------------------------------------------------------------------------------
""" Classe que controla o fluxo do jogo"""

class GameController():

  __enemy_table = [
    Enemy.create_enemy("Cata-livro,2,4,2,Doce"),
    Enemy.create_enemy("Tilápia,40,10,1,Água"),
    Enemy.create_enemy("Vampiro Carpinteiro,60,7,5,Sangue")
  ]

  # Atributos
  def __init__(self):
    self.__hero = Hero(
      name="CAT, o Gato Espinho",
      health=80,
      level=1,
      force=13,
      special="Magia transcendente"
    )
    self.__actual_enemy = None



  # Métodos Get
  @property
  def hero(self):
    return self.__hero

  @property
  def actual_enemy(self):
      return self.__actual_enemy



  # Outros métodos
  def select_enemy(self):
    selected_enemy = self.__enemy_table[random.randint(0, len(self.__enemy_table) - 1)]
    self.__actual_enemy = selected_enemy


  def start_battle(self):
    """ Gere as batalhas de turno """

    print("Iniciando batalha!\n")
    self.select_enemy()

    if self.actual_enemy is not None:
      while self.hero.health > 0 and self.actual_enemy.health > 0:
        print("-------- Detalhes dos Personagens --------")
        print(self.hero.return_entity_info())
        print("") # pular uma linha
        print(self.actual_enemy.return_entity_info())
        print("------------------------------------------\n")

        # trava o jogo aqui
        input("Pressione Enter para atacar...")

        # escolher o tipo de ataque
        choice = input("Escolha (1 - Ataque Normal, 2 - Ataque Especial): ")
        choice = int(choice)

        print("") # pular uma linha

        if choice != 1 and choice != 2:
          print("Escolha inválida. Tente novamente\n")
        else:
          # ataque do player
          self.hero.attack(atk_type=choice, target=self.actual_enemy)

          if self.actual_enemy.health > 0:
            # ataque do inimigo (sempre 1 o tipo, ataque basico)
            self.actual_enemy.attack(1, target=self.hero)

      # Mensagem de encerramento de batalha
      if self.hero.health == 0:
        print(f"{self.hero.name} foi derrotado")
      elif self.actual_enemy.health == 0:
        print(f"{self.actual_enemy.name} foi derrotado")
        print("Parabéns, você venceu!")

      print(f"Batalha encerrada")

# ---------------------------------------------------------------------------------------