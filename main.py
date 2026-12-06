import pygame

# Initialize Pygame and create the window
pygame.init()
pygame.font.init()

SCREEN_WIDTH = 1024
SCREEN_HEIGHT = 768

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Geese VS Warriors")

clock = pygame.time.Clock()
FPS = 60

# Import game modules AFTER creating the display
import map
import goose
from enemy import Enemy
import storyandintro
import endofgame


# Game states
INTRO = "intro"
PLAYING = "playing"
PAUSED = "paused"
OUTRO = "outro"

game_state = INTRO
running = True

# Intro and outro variables
current_page = 0
success = False

# Enemy list
enemies = []

TOTAL_ENEMIES = 15
SPAWN_INTERVAL = 1.5

enemies_spawned = 0
spawn_timer = 0


# Main game loop
while running:

    # Calculate time between frames
    dt = clock.tick(FPS) / 1000
    current_time = pygame.time.get_ticks()

    # Handle events
    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        # INTRO
        if game_state == INTRO:
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                current_page += 1

                if current_page >= len(storyandintro.intro_texts):
                    game_state = PLAYING

        # PLAYING
        elif game_state == PLAYING:

            goose.handle_event(event)

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_p:
                    game_state = PAUSED

        # PAUSED
        elif game_state == PAUSED:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    game_state = PLAYING

                elif event.key == pygame.K_p:
                    game_state = PLAYING

        # OUTRO
        elif game_state == OUTRO:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    running = False


    # INTRO SCREEN
    if game_state == INTRO:
        storyandintro.display_intro_text(screen, current_page)

    # PLAYING SCREEN
    elif game_state == PLAYING:
        map.draw_map(screen)

        # Only start spawning enemies once all 5 towers are placed
        if len(goose.towers) == 5 and enemies_spawned < TOTAL_ENEMIES:
            spawn_timer += dt

            if spawn_timer >= SPAWN_INTERVAL:
                enemies.append(Enemy(map.waypoints))
                enemies_spawned += 1
                spawn_timer = 0

        # Update and draw enemies
        for enemy in enemies[:]:
            enemy.update(dt)

            # An enemy reaching the end means the player loses
            if enemy.reached_end:
                success = False
                game_state = OUTRO
                break

            # Remove defeated enemies
            if not enemy.alive:
                enemies.remove(enemy)
            else:
                enemy.draw(screen)

        if game_state == PLAYING:
            goose.update_and_draw(screen, enemies, current_time)

            # All enemies have spawned and been defeated
            if enemies_spawned == TOTAL_ENEMIES and len(enemies) == 0:
                success = True
                game_state = OUTRO

    # PAUSED SCREEN
    elif game_state == PAUSED:

        # Keep the current game visible behind the pause message
        map.draw_map(screen)

        for enemy in enemies:
            enemy.draw(screen)

        for tower in goose.towers:
            screen.blit(goose.idle_goose_images[0], (tower[0], tower[1]))


        pause_font = pygame.font.SysFont(None, 72)
        pause_text = pause_font.render("PAUSED", True, (255, 255, 255))

        screen.blit(
            pause_text,
            (SCREEN_WIDTH // 2 - pause_text.get_width() // 2,
             SCREEN_HEIGHT // 2)
        )


    # OUTRO SCREEN
    elif game_state == OUTRO:
        screen.fill((0, 0, 0))

        endofgame.display_outro_text(screen, success)


    # Update display
    pygame.display.flip()


pygame.quit()
