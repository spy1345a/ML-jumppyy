from ast import Constant
from subprocess import HIGH_PRIORITY_CLASS
from turtle import width

import pygame

# ======================== config ======================== #
width = 640
height = 360
Fps = 60
running = True
clock = pygame.time.Clock()
# ===================== End of config ==================== # 

def start_game(
                width: int = 640,
                height: int = 360,
                running: bool = True,
                fps: int = 60
            ) -> None:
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