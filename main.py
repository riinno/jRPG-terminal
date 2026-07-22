# Code by Riinno, 2026

# ------------------------------------------------------------
# Importando libs

#from models.entities.enemy import Enemy
#from models.entities.hero import Hero
from models.controllers.game_controller import GameController

# ------------------------------------------------------------
# Loop central do jogo

game_controller = GameController()
game_controller.start_battle()

# ------------------------------------------------------------