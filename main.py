import pygame
import sys
import math
from constants import *
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    
    font = pygame.font.SysFont("Arial", 24)
    total_time = 0
    dt = 0
    
    # Spilltilstand
    score = 0
    lives = 3
    asteroids_destroyed = 0
    game_speed = 1.0
    invulnerable_timer = 0 

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    asteroid_field = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        # 1. Oppdatering
        effective_dt = dt * game_speed
        updatable.update(effective_dt)
        total_time += dt
        
        if invulnerable_timer > 0:
            invulnerable_timer -= dt

        # 2. Kollisjoner
        for asteroid in asteroids:
            # Sjekk kollisjon med spiller (kun hvis ikke udødelig)
            if invulnerable_timer <= 0 and asteroid.collides_with(player):
                log_event("player_hit")
                lives -= 1
                if lives <= 0:
                    print(f"Game over! Final Score: {score}")
                    sys.exit()
                else:
                    # Respawn uten blinking
                    player.position = pygame.Vector2(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
                    invulnerable_timer = 2.0 

            # Sjekk kollisjon med skudd
            for shot in shots:
                if asteroid.collides_with(shot):
                    log_event("asteroid_shot")
                    score += 10
                    asteroids_destroyed += 1
                    
                    # Bonuser
                    if asteroids_destroyed % 50 == 0: lives += 1
                    if asteroids_destroyed % 20 == 0: game_speed += 0.1
                    
                    shot.kill()
                    asteroid.split()

        log_state()

        # 3. Tegning (Ingen blinking her nå)
        screen.fill("black")
        
        for obj in drawable:
            if obj == player and invulnerable_timer > 0:
                # Tegn spilleren rød når han er udødelig
                obj.draw(screen, color="red")
            else:
                # Tegn alt annet normalt
                obj.draw(screen)

        # UI - Score og Liv
        ui_text = font.render(f"Score: {score}  Lives: {lives}  Speed: {game_speed:.1f}x", True, "white")
        screen.blit(ui_text, (10, 10))

        # Regnbue-timer
        r = int(math.sin(total_time * 3) * 127 + 128)
        g = int(math.sin(total_time * 3 + 2) * 127 + 128)
        b = int(math.sin(total_time * 3 + 4) * 127 + 128)
        timer_text = font.render(f"Time: {int(total_time)}s", True, (r, g, b))
        text_rect = timer_text.get_rect(topright=(SCREEN_WIDTH - 10, 10))
        screen.blit(timer_text, text_rect)

        pygame.display.flip()
        dt = clock.tick(60) / 1000

if __name__ == "__main__":
    main()
