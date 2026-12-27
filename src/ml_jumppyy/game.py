import pygame

def start_game(width: int = 800, height: int = 600):
    pygame.init()
    screen = pygame.display.set_mode((width, height))
    return screen

 
def main():
    start_game()
    
    pass