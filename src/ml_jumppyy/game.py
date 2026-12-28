import pygame
from pathlib import Path

# ========= config ========= #
Assets = Path(__file__).resolve().parent / "assets"
# ====== End of config ===== #

def start_game(
                width: int = 640,
                height: int = 360,
                running: bool = True,
                fps: int = 60
            ) -> None:

    # ======== Game init ======= #
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    clock = pygame.time.Clock()
    # ==== Assets preloading === #
    background = pygame.image.load(Assets / "Bg.png").convert()
    player = pygame.image.load(Assets / "Bug_kinda.png").convert_alpha()
    player_rect = player.get_rect()

    player_rect.x = 100
    player_rect.y = 100
# ======== Gameloop ======== #
    while running:
        # ========== Event ========= #
        for event in pygame.event.get():
            # ======== quitting ======== #
            if event.type == pygame.QUIT:
                running = False

        # ========= Drawing ======== #
        
        # ======= Background ======= #
        screen.blit(background,(0,0))

        # ========= Player ========= #
        

        pygame.display.flip()
        clock.tick(fps)
    
    pygame.quit()


def main():
    start_game()


if __name__ == "__main__":
    main()