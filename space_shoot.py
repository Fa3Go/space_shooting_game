import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
WIDTH, HEIGHT = 600, 800
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Shooter")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Player settings
PLAYER_WIDTH, PLAYER_HEIGHT = 50, 50
PLAYER_VEL = 6
PLAYER_HEALTH = 20

# Bullet settings
BULLET_VEL = 7
ENEMY_BULLET_VEL = 5
LASER_VEL = 10

# Enemy settings
ENEMY_WIDTH, ENEMY_HEIGHT = 50, 50
ENEMY_VEL = 1

# Boss settings
BOSS_WIDTH, BOSS_HEIGHT = 200, 200
BOSS_VEL = 1
BOSS_HEALTH = 50

# Load images
PLAYER_IMG = pygame.image.load("player.png")
ENEMY_IMG = pygame.image.load("enemy.png")
BOSS_IMG = pygame.image.load("boss.png")
BULLET_IMG = pygame.image.load("bullet.png")
ENEMY_BULLET_IMG = pygame.image.load("enemy_bullet.png")
LASER_IMG = pygame.image.load("laser.png")
BG = pygame.transform.scale(pygame.image.load("background1.jpg"), (WIDTH, HEIGHT))

# Load and play background music
pygame.mixer.music.load(
    "background_music.mp3"
)  # Ensure this file exists in your working directory
pygame.mixer.music.set_volume(0.2)  # Set the volume
pygame.mixer.music.play(-1)  # Play the music in a loop


# Define player class
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.scale(PLAYER_IMG, (PLAYER_WIDTH, PLAYER_HEIGHT))
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, HEIGHT - 50)
        self.vel = PLAYER_VEL
        self.health = PLAYER_HEALTH
        self.is_hit = False  # Flag to track if player is hit
        self.last_hit_time = 0  # Time tracker for flicker effect

    def move(self, keys):
        if keys[pygame.K_LEFT] and self.rect.left - self.vel > 0:
            self.rect.x -= self.vel
        if keys[pygame.K_RIGHT] and self.rect.right + self.vel < WIDTH:
            self.rect.x += self.vel
        if keys[pygame.K_UP] and self.rect.top - self.vel > 0:
            self.rect.y -= self.vel
        if keys[pygame.K_DOWN] and self.rect.bottom + self.vel < HEIGHT:
            self.rect.y += self.vel
        if keys[pygame.K_a] and self.rect.left - self.vel > 0:
            self.rect.x -= self.vel
        if keys[pygame.K_d] and self.rect.right + self.vel < WIDTH:
            self.rect.x += self.vel
        if keys[pygame.K_w] and self.rect.top - self.vel > 0:
            self.rect.y -= self.vel
        if keys[pygame.K_s] and self.rect.bottom + self.vel < HEIGHT:
            self.rect.y += self.vel

    def hit(self, damage):
        if not self.is_hit:  # Only apply damage if player is not currently flickering
            self.health -= damage
            self.is_hit = True
            self.last_hit_time = pygame.time.get_ticks()

    def update(self):
        # Check if the player is currently flickering due to being hit
        current_time = pygame.time.get_ticks()
        if self.is_hit:
            # Toggle visibility every 200 milliseconds (flicker effect)
            if (current_time - self.last_hit_time) % 400 < 200:
                self.image.set_alpha(0)  # Make player sprite invisible
            else:
                self.image.set_alpha(255)  # Make player sprite visible
            # Stop flickering after 1 second (1000 milliseconds)
            if current_time - self.last_hit_time > 1000:
                self.is_hit = False
                self.image.set_alpha(255)  # Ensure player sprite is fully visible


# Define bullet class
class Bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, image, vel, damage):
        super().__init__()
        self.image = pygame.transform.scale(image, (10, 30))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.vel = vel
        self.damage = damage

    def update(self):
        self.rect.y -= self.vel
        if self.rect.y < 0 or self.rect.y > HEIGHT:
            self.kill()


# Define Laser class
class Laser(pygame.sprite.Sprite):
    def __init__(self, x, y, image, vel, damage):
        super().__init__()
        self.image = pygame.transform.scale(image, (100, 300))
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.vel = vel
        self.damage = damage

    def update(self):
        self.rect.y -= self.vel
        if self.rect.y < 0 or self.rect.y > HEIGHT:
            self.kill()


# Define enemy class
class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.scale(ENEMY_IMG, (ENEMY_WIDTH, ENEMY_HEIGHT))
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, WIDTH - ENEMY_WIDTH)
        self.rect.y = random.randint(-100, -40)
        self.vel = ENEMY_VEL

    def update(self):
        self.rect.y += self.vel
        if self.rect.top > HEIGHT:
            self.rect.x = random.randint(0, WIDTH - ENEMY_WIDTH)
            self.rect.y = random.randint(-100, -40)

    def fire(self):
        bullet = Bullet(
            self.rect.centerx,
            self.rect.bottom,
            ENEMY_BULLET_IMG,
            -ENEMY_BULLET_VEL,
            damage=1,
        )
        return bullet


# Define boss class
class Boss(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.transform.scale(BOSS_IMG, (BOSS_WIDTH, BOSS_HEIGHT))
        self.rect = self.image.get_rect()
        self.rect.center = (WIDTH // 2, -BOSS_HEIGHT // 2)
        self.vel = BOSS_VEL
        self.health = BOSS_HEALTH
        self.dx = 0  # Horizontal movement direction
        self.dy = 0  # Vertical movement direction
        self.change_direction_delay = (
            1000  # Delay to change direction (in milliseconds)
        )
        self.last_direction_change = pygame.time.get_ticks()

    def update(self):
        # Change direction randomly after a delay
        current_time = pygame.time.get_ticks()
        if current_time - self.last_direction_change > self.change_direction_delay:
            self.dx = random.choice([-1, 0, 1])
            self.dy = random.choice([-1, 0, 1])
            self.last_direction_change = current_time

        # Update boss position based on direction and velocity
        self.rect.x += self.dx * self.vel
        self.rect.y += self.dy * self.vel

        # Keep boss within screen boundaries
        if self.rect.left < 0:
            self.rect.left = 0
        elif self.rect.right > WIDTH:
            self.rect.right = WIDTH

        if self.rect.top < 0:
            self.rect.top = 0
        elif self.rect.bottom > HEIGHT // 2:
            self.rect.bottom = HEIGHT // 2

    def hit(self, damage):
        self.health -= damage
        if self.health <= 0:
            self.kill()

    def fire(self):
        bullet = Bullet(
            self.rect.centerx,
            self.rect.bottom,
            ENEMY_BULLET_IMG,
            -ENEMY_BULLET_VEL,
            damage=1,
        )
        return bullet

    def fire_laser(self):
        laser = Laser(
            self.rect.centerx, self.rect.bottom, LASER_IMG, -LASER_VEL, damage=5
        )
        return laser


# Function to draw the scoreboard and health bar
def draw_ui(win, score, health):
    font = pygame.font.SysFont("comicsans", 30)
    score_text = font.render(f"Score: {score}", True, WHITE)
    win.blit(score_text, (WIDTH - score_text.get_width() - 10, 10))

    # Draw health bar
    health_bar_width = 200
    health_bar_height = 20
    health_ratio = health / PLAYER_HEALTH
    pygame.draw.rect(win, RED, (10, 40, health_bar_width, health_bar_height))
    pygame.draw.rect(
        win, GREEN, (10, 40, health_bar_width * health_ratio, health_bar_height)
    )


def game_over_screen(win, message, color):
    win.fill(WHITE)
    font = pygame.font.SysFont("comicsans", 80)
    font1 = pygame.font.SysFont("comicsans", 30)
    game_over_text = font.render(message, True, color)
    play_again_text = font1.render("Press 'Space' to Play Again", True, BLACK)
    win.blit(
        game_over_text,
        (
            WIDTH // 2 - game_over_text.get_width() // 2,
            HEIGHT // 2 - game_over_text.get_height() // 2,
        ),
    )
    win.blit(
        play_again_text,
        (
            WIDTH // 2 - play_again_text.get_width() // 2,
            HEIGHT // 2 + game_over_text.get_height(),
        ),
    )
    pygame.display.update()

    waiting = True
    while waiting:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:

                waiting = False


# Main function
def main():
    while True:
        run = True
        clock = pygame.time.Clock()

        player = Player()
        bullets = pygame.sprite.Group()
        enemy_bullets = pygame.sprite.Group()
        lasers = pygame.sprite.Group()
        enemies = pygame.sprite.Group()
        boss = None

        all_sprites = pygame.sprite.Group()
        all_sprites.add(player)

        score = 0
        boss_level = False
        enemy_spawn_time = 2000  # Time in milliseconds between enemy spawns
        last_spawn_time = pygame.time.get_ticks()
        enemy_fire_time = 2000  # Time in milliseconds between enemy fires
        last_enemy_fire_time = pygame.time.get_ticks()
        boss_fire_time = 1000  # Time in milliseconds between boss fires
        last_boss_fire_time = pygame.time.get_ticks()
        boss_laser_time = 5000  # Time in milliseconds between boss laser fires
        last_boss_laser_time = pygame.time.get_ticks()
        bullet_fire_rate = (
            200  # Time in milliseconds between consecutive player bullet fires
        )
        last_bullet_fire_time = pygame.time.get_ticks()

        scroll_speed = 1
        bg_y = 0  # Initial y-coordinate for scrolling background

        while run:
            clock.tick(60)
            current_time = pygame.time.get_ticks()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    quit()
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE and len(bullets):
                        bullet = Bullet(
                            player.rect.centerx,
                            player.rect.top,
                            BULLET_IMG,
                            BULLET_VEL,
                            damage=1,
                        )
                        bullets.add(bullet)
                        all_sprites.add(bullet)

            keys = pygame.key.get_pressed()
            player.move(keys)
            player.update()

            bullets.update()
            enemy_bullets.update()
            lasers.update()
            enemies.update()

            # Check for automatic firing of bullets
            if current_time - last_bullet_fire_time > bullet_fire_rate:
                bullet = Bullet(
                    player.rect.centerx,
                    player.rect.top,
                    BULLET_IMG,
                    BULLET_VEL,
                    damage=1,
                )
                bullets.add(bullet)
                all_sprites.add(bullet)
                last_bullet_fire_time = current_time

            # Check for collisions between bullets and enemies
            hits = pygame.sprite.groupcollide(bullets, enemies, True, True)
            score += len(hits)

            # Check for collisions between player and enemy bullets
            enemy_hits = pygame.sprite.spritecollide(player, enemy_bullets, True)
            for bullet in enemy_hits:
                player.hit(bullet.damage)
                if player.health <= 0:
                    run = False
                    game_over_message = "GAME OVER"
                    game_over_color = RED

            # Check for collisions between player and lasers
            laser_hits = pygame.sprite.spritecollide(player, lasers, True)
            for laser in laser_hits:
                player.hit(laser.damage)
                if player.health <= 0:
                    run = False
                    game_over_message = "GAME OVER"
                    game_over_color = RED

            # Spawn new enemies
            if current_time - last_spawn_time > enemy_spawn_time:
                enemy = Enemy()
                enemies.add(enemy)
                all_sprites.add(enemy)
                last_spawn_time = current_time

            # Enemies fire bullets
            if current_time - last_enemy_fire_time > enemy_fire_time:
                for enemy in enemies:
                    bullet = enemy.fire()
                    enemy_bullets.add(bullet)
                    all_sprites.add(bullet)
                last_enemy_fire_time = current_time

            # Check if it's time for the boss to appear
            if score >= 10 and not boss_level:
                boss = Boss()
                all_sprites.add(boss)
                boss_level = True

            if boss_level and boss:
                boss.update()
                # Boss fires bullets
                if current_time - last_boss_fire_time > boss_fire_time:
                    bullet = boss.fire()
                    enemy_bullets.add(bullet)
                    all_sprites.add(bullet)
                    last_boss_fire_time = current_time

                # Boss fires lasers
                if current_time - last_boss_laser_time > boss_laser_time:
                    laser = boss.fire_laser()
                    lasers.add(laser)
                    all_sprites.add(laser)
                    last_boss_laser_time = current_time

                # Check for collisions between player bullets and boss
                boss_hits = pygame.sprite.spritecollide(boss, bullets, True)
                for bullet in boss_hits:
                    boss.hit(bullet.damage)
                if not boss.alive():
                    run = False
                    game_over_message = "YOU WIN"
                    game_over_color = GREEN

            # Scroll the background
            bg_y += scroll_speed
            if bg_y > HEIGHT:
                bg_y = 0

            WIN.blit(BG, (0, bg_y - HEIGHT))
            WIN.blit(BG, (0, bg_y))
            all_sprites.draw(WIN)
            draw_ui(WIN, score, player.health)
            pygame.display.update()

        game_over_screen(
            WIN, game_over_message, game_over_color
        )  # Display the game over screen and wait for a key press to restart the game


if __name__ == "__main__":
    main()
