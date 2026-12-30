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
    
    # ====== Player values ===== #
    gravity = 1 
    velocity_y = 0
    jump_velocity = -12

    # ====== Enemy values ====== #
    enemy_speed = -5 
    
    # ==== Assets preloading === #
    background = pygame.image.load(Assets / "Bg.png").convert()
    
    player = pygame.image.load(Assets / "Bug_kinda.png").convert_alpha()
    player_rect = player.get_rect()

     # ==== Player spawn temp === # WILL REMOVE 
    player_rect.x = 100
    player_rect.y = 100

    # ========= Ground ========= #
    ground = pygame.image.load(Assets / "ground.png").convert()
    ground_rect = ground.get_rect()
    ground_rect.bottom = height

    # ========== Enemy ========= #
    enemy = pygame.image.load(Assets / "big_rock.png").convert_alpha()
    enemy_rect = enemy.get_rect()

    # == TEMP WILL BE REMOVED == #
    enemy_rect.left = width
    enemy_rect.bottom = ground_rect.top

# ======== Gameloop ======== #
    while running:
        # ========== Event ========= #
        for event in pygame.event.get():
            # ======== quitting ======== #
            if event.type == pygame.QUIT:
                running = False
            # ======== Jumpping ======== #
            if event.type == pygame.KEYDOWN:
                 if event.key == pygame.K_SPACE:
                    if player_rect.bottom == ground_rect.top:
                        velocity_y = jump_velocity
        # ========= Drawing ======== #
        
        # ======= Background ======= #
        screen.blit(background,(0,0))

        # ========= Ground ========= #
        screen.blit(ground,ground_rect)

        # ======= Enemy Rock ======= #
        screen.blit(enemy,enemy_rect)
        
        enemy_rect.x += enemy_speed

        # ========= Player ========= #
        screen.blit(player,player_rect)

        # ========= gravity ======== #
        velocity_y += gravity
        player_rect.y += velocity_y

        # ======= Collucation ====== #
        if player_rect.bottom >= ground_rect.top:
            player_rect.bottom = ground_rect.top
            velocity_y = 0

        if player_rect.left >= enemy_rect.right:
             enemy_speed = 0
       
        pygame.display.flip()
        clock.tick(fps)
    
    pygame.quit()



def main():
    start_game()


if __name__ == "__main__":
    main()