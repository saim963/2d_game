import pygame
import random
from enum import Enum

# --- Constants ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
PLAYER_SIZE = 50
TARGET_SIZE = 30
MOVEMENT_SPEED = 300
GAME_DURATION = 30

WHITE = (255, 255, 255)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLACK = (0, 0, 0)

# --- Game States ---
class GameState(Enum):
    START = 0
    PLAYING = 1
    GAME_OVER = 2


# --- Player Entity ---
class Player:
    def __init__(self):
        self.rect = pygame.Rect(0, 0, PLAYER_SIZE, PLAYER_SIZE)
        self.velocity = pygame.Vector2(0, 0)
        self.reset()

    def reset(self):
        self.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)

    def handle_input(self):
        keys = pygame.key.get_pressed()
        direction = pygame.Vector2(0, 0)

        if keys[pygame.K_LEFT]:
            direction.x -= 1
        if keys[pygame.K_RIGHT]:
            direction.x += 1
        if keys[pygame.K_UP]:
            direction.y -= 1
        if keys[pygame.K_DOWN]:
            direction.y += 1

        if direction.length() > 0:
            direction = direction.normalize()

        self.velocity = direction * MOVEMENT_SPEED

    def update(self, dt):
        self.rect.x += self.velocity.x * dt
        self.rect.y += self.velocity.y * dt

        # Clamp
        self.rect.x = max(0, min(self.rect.x, SCREEN_WIDTH - PLAYER_SIZE))
        self.rect.y = max(0, min(self.rect.y, SCREEN_HEIGHT - PLAYER_SIZE))


# --- Target Entity ---
class Target:
    def __init__(self):
        self.rect = pygame.Rect(0, 0, TARGET_SIZE, TARGET_SIZE)

    def spawn(self, player_rect):
        for _ in range(100):  # safe attempt limit
            self.rect.x = random.randint(0, SCREEN_WIDTH - TARGET_SIZE)
            self.rect.y = random.randint(0, SCREEN_HEIGHT - TARGET_SIZE)

            if not self.rect.colliderect(player_rect):
                return

        raise RuntimeError("Failed to spawn target safely.")


# --- Game Controller ---
class Game:
    def __init__(self):
        pygame.init()
        self.window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Chase the Square!")
        self.clock = pygame.time.Clock()

        self.font = pygame.font.SysFont("Arial", 30)
        self.large_font = pygame.font.SysFont("Arial", 50, bold=True)

        self.state = GameState.START

        self.player = Player()
        self.target = Target()

        self.score = 0
        self.time_left = GAME_DURATION

        self.score_surface = None
        self.last_time_display = -1
        self.time_surface = None

        self.reset()

    def reset(self):
        self.player.reset()
        self.target.spawn(self.player.rect)

        self.score = 0
        self.time_left = GAME_DURATION

        self.update_score_surface()
        self.update_time_surface()

    def update_score_surface(self):
        self.score_surface = self.font.render(f"Score: {self.score}", True, BLACK)

    def update_time_surface(self):
        seconds = int(self.time_left)
        self.time_surface = self.font.render(f"Time: {seconds}", True, BLACK)
        self.last_time_display = seconds

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.state in (GameState.START, GameState.GAME_OVER):
                        self.reset()
                        self.state = GameState.PLAYING

        return True

    def update(self, dt):
        if self.state != GameState.PLAYING:
            return

        self.player.handle_input()
        self.player.update(dt)

        # Collision
        if self.player.rect.colliderect(self.target.rect):
            self.score += 1
            self.update_score_surface()
            self.target.spawn(self.player.rect)

        # Timer
        self.time_left -= dt
        if int(self.time_left) != self.last_time_display:
            self.update_time_surface()

        if self.time_left <= 0:
            self.state = GameState.GAME_OVER

    def render(self):
        self.window.fill(WHITE)

        if self.state == GameState.START:
            text = self.large_font.render("Press SPACE to Start", True, BLACK)
            self.window.blit(text, text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)))

        elif self.state == GameState.PLAYING:
            pygame.draw.rect(self.window, GREEN, self.player.rect)
            pygame.draw.rect(self.window, RED, self.target.rect)

            self.window.blit(self.score_surface, (10, 10))
            self.window.blit(self.time_surface, (10, 50))

        elif self.state == GameState.GAME_OVER:
            text1 = self.large_font.render("GAME OVER", True, BLACK)
            text2 = self.font.render(f"Final Score: {self.score}", True, BLACK)
            text3 = self.font.render("Press SPACE to Restart", True, BLACK)

            self.window.blit(text1, text1.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50)))
            self.window.blit(text2, text2.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2)))
            self.window.blit(text3, text3.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 50)))

        pygame.display.flip()

    def run(self):
        running = True

        while running:
            dt = self.clock.tick(60) / 1000.0

            running = self.handle_events()
            self.update(dt)
            self.render()

        pygame.quit()


if __name__ == "__main__":
    Game().run()