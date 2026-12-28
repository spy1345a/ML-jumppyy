from ast import Constant
from turtle import width

import pygame

# ======================== config ======================== #
width = 640
height = 360
Fps = 60
running = True
clock = pygame.time.Clock()
# ===================== End of config ==================== # 

def start_game(width=640,height=360,running=True):
# ======================= Game init ====================== #
    pygame.init()
    screen = pygame.display.set_mode((width, height))

# ======================= Gameloop ======================= #
    while running:
        for event in pygame.event.get():
            # ======== quitting ======== #
            if event.type == pygame.QUIT:
                running = False
    
    clock.tick(Fps)
    pygame.quit()


def main():
    start_game()


if __name__ == "__main__":
    main()