import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state

def main():
    # 1. Initialiser pygame
    pygame.init()
    
    # 2. Opprett spillvinduet
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    
    # 3. Print informasjon (viktig for testene)
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # 4. Spill-loop (Infinite while loop)
    while True:
        # Kall log_state() i hver iterasjon
        log_state()

        # Behandle hendelseskøen
        for event in pygame.event.get():
            # Sjekk om brukeren har lukket vinduet
            if event.type == pygame.QUIT:
                return

        # Fyll skjermen med sort farge
        screen.fill("black")
        
        # Oppdater skjermen (må gjøres sist)
        pygame.display.flip()

if __name__ == "__main__":
    main()
