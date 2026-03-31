import pygame
import random

# Initialize Pygame
pygame.init()

# Screen Dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Chase the Square!")

# Colors
WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# Game Variables
PLAYER_SIZE = 50
TARGET_SIZE = 30
MOVEMENT_SPEED = 5

player_x = (SCREEN_WIDTH - PLAYER_SIZE) // 2
player_y = (SCREEN_HEIGHT - PLAYER_SIZE) // 2

target_x = random.randint(0, SCREEN_WIDTH - TARGET_SIZE)
target_y = random.randint(0, SCREEN_HEIGHT - TARGET_SIZE)

score = 0
font = pygame.font.SysFont("Arial", 30)

def main():
    global player_x, player_y, target_x, target_y, score
    
    clock = pygame.time.Clock()
    running = True

    while running:
        window.fill(WHITE)

        # Event Handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Player Movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 0:
            player_x -= MOVEMENT_SPEED
        if keys[pygame.K_RIGHT] and player_x < SCREEN_WIDTH - PLAYER_SIZE:
            player_x += MOVEMENT_SPEED
        if keys[pygame.K_UP] and player_y > 0:
            player_y -= MOVEMENT_SPEED
        if keys[pygame.K_DOWN] and player_y < SCREEN_HEIGHT - PLAYER_SIZE:
            player_y += MOVEMENT_SPEED

        # Collision Detection
        player_rect = pygame.Rect(player_x, player_y, PLAYER_SIZE, PLAYER_SIZE)
        target_rect = pygame.Rect(target_x, target_y, TARGET_SIZE, TARGET_SIZE)

        if player_rect.colliderect(target_rect):
            score += 1
            target_x = random.randint(0, SCREEN_WIDTH - TARGET_SIZE)
            target_y = random.randint(0, SCREEN_HEIGHT - TARGET_SIZE)

        # Rendering
        pygame.draw.rect(window, GREEN, player_rect)
        pygame.draw.rect(window, RED, target_rect)

        # Display Score
        score_text = font.render(f"Score: {score}", True, BLACK)
        window.blit(score_text, (10, 10))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
