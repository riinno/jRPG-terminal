# Code by Riinno, 2026

# ---------------------------------
# Importando libs

from models.enemy import Enemy
from models.hero import Hero

# ---------------------------------
# Loop central do jogo

hero1 = Hero(
  name="Gato Espinho", 
  health=10,
  level=0, 
  special="Magia transcendente"
)

enemy1 = Enemy(
  name="Cata-livro",
  health=2,
  level=0,
  element="Doce"
)

print(hero1.return_entity_info())
print(enemy1.return_entity_info())

# ---------------------------------