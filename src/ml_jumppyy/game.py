from ast import Constant
from turtle import width

import pygame

# ======================== config ======================== #
width = 800
height = 600
running = True
# ===================== End of config ==================== # 

def start_game(width=800,height=600,running=True):
# ======================= Game init ====================== #
    pygame.init()
    screen = pygame.display.set_mode((width, height))

# ======================= Gameloop ======================= #
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

    pygame.quit()


def main():
    start_game()


if __name__ == "__main__":
    main()