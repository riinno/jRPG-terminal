# Code by Riinno, 2026

# --------------------------------------------------------------------------
# Importando libs

from models.entities.hero import Hero
from models.entities.enemy import Enemy

# --------------------------------------------------------------------------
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
    selected_enemy = self.__enemy_table[1] # Editar isso para ser aleatorio de verdade
    self.__actual_enemy = selected_enemy


  def start_battle(self):
    """ Gere as batalhas de turno """

    print("Iniciando batalha!")
    self.select_enemy()

    if self.actual_enemy is not None:
      while self.hero.health > 0 and self.actual_enemy.health > 0:
        print("\n-------- Detalhes dos Personagens --------")
        print(self.hero.return_entity_info())
        print(self.actual_enemy.return_entity_info())

        input("Pressione Enter para atacar...")
        choice = input("Escolha (1 - Ataque Normal, 2 - Ataque Especial)")

        print(choice)

# --------------------------------------------------------------------------