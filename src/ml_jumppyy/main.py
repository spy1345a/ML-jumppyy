# ======================= Importes ======================= #
from .game import start_game
# ==================== End of importes =================== #

# ========= Config ========= #
width = 640
height = 360
Fps = 60
running = True



def main ():
    print("Lanching the game")
    screen = start_game()
    

if __name__ == "__main__":
    main()