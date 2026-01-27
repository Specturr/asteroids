import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT)) # instance of GUI window
    
    # Game loop
    while (True):
        log_state()
        # Event queue loop
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return # close window if user quits
            
        screen.fill("black")
        pygame.display.flip() # refresh screen
        
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    

if __name__ == "__main__":
    main()
