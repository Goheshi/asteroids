import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state
from player import Player

def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"Screen width: {str(SCREEN_WIDTH)}")
    print(f"Screen height: {str(SCREEN_HEIGHT)}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    player = Player((SCREEN_WIDTH / 2), (SCREEN_HEIGHT / 2))
    dt = 0

    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        player.draw(screen)
        pygame.display.flip()

        # Limit framerate to 60 fps
        clock.tick(60)
        dt = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
