import pygame
import os
import random

# Load enemy images from the respective folder.
# Variable here to update once if file path ever changes instead of needing to update each path individually
ENEMY_PATH = os.path.join("assets", "enemy")

enemy_w_walking = [
    pygame.image.load(os.path.join(ENEMY_PATH, "enemy_w_walking_0.png")).convert_alpha(),
    pygame.image.load(os.path.join(ENEMY_PATH, "enemy_w_walking_1.png")).convert_alpha()
]

enemy_m_walking = [
    pygame.image.load(os.path.join(ENEMY_PATH, "enemy_m_walking_0.png")).convert_alpha(),
    pygame.image.load(os.path.join(ENEMY_PATH, "enemy_m_walking_1.png")).convert_alpha()
]

# I'm not sure whether we learnt this in class or not, but this draws on my own knowledge of
# Game development and OOB programming. Classes provide a blueprint for the enemy that main
# can then instantiate and manage with greater fidelity than the files my classmates made.
class Enemy:

    def __init__(self, waypoints):
        # Enemy appearance and position
        self.width = 100
        self.height = 100

        # Waypoints from map.py
        self.waypoints = waypoints
        self.waypoint_index = 0

        # Start at the first waypoint
        self.x = waypoints[0][0] - self.width // 2
        self.y = waypoints[0][1] - self.height // 2

        # Enemy stats
        self.max_health = 100
        self.health = self.max_health
        self.speed = 100

        # Enemy state
        self.alive = True
        self.reached_end = False

        self.rect = pygame.Rect(self.x, self.y, self.width, self.height)

        # Randomly choose male or female enemy sprites
        self.images = random.choice([enemy_w_walking, enemy_m_walking])

        # Animation variables for walkign animation
        self.frame_index = 0
        self.animation_timer = 0
        self.animation_speed = 0.2
        self.facing_left = False

    def update(self, dt):

        if not self.alive or self.reached_end:
            return

        # Update walking animation
        self.animation_timer += dt

        if self.animation_timer >= self.animation_speed:
            self.frame_index = (self.frame_index + 1) % len(self.images)
            self.animation_timer = 0

        if self.waypoint_index >= len(self.waypoints):
            self.reached_end = True
            self.alive = False
            return

        # Get the current target waypoint
        target_x, target_y = self.waypoints[self.waypoint_index]

        # Calculate the enemy's center position
        center_x = self.x + self.width // 2
        center_y = self.y + self.height // 2

        dx = target_x - center_x
        dy = target_y - center_y

        distance = (dx ** 2 + dy ** 2) ** (1/2)

        # Move towards the waypoint
        movement = self.speed * dt

        if distance <= movement:
            # Snap to the waypoint
            self.x = target_x - self.width // 2
            self.y = target_y - self.height // 2

            self.waypoint_index += 1

            # Check whether the enemy finished the path
            if self.waypoint_index >= len(self.waypoints):
                self.reached_end = True
                self.alive = False

        elif distance > 0:
            # Move towards the waypoint
            self.x += (dx / distance) * movement
            self.y += (dy / distance) * movement

        # Update collision rectangle
        self.rect.topleft = (round(self.x), round(self.y))

        if dx < 0:
            self.facing_left = True
        elif dx > 0:
            self.facing_left = False

    def take_damage(self, damage):

        if not self.alive:
            return

        self.health -= damage

        if self.health <= 0:
            self.health = 0
            self.alive = False

    def draw(self, screen):

        if not self.alive:
            return

        # Draw enemy
        self.rect.topleft = (round(self.x), round(self.y))

        # Draw current walking animation frame
        image = pygame.transform.scale(
            self.images[self.frame_index],
            (self.width, self.height)
        )

        if self.facing_left:
            image = pygame.transform.flip(image, True, False)

        screen.blit(image, self.rect)

        # Draw health bar
        offset_right = 10
        offset_left = 30
        bar_width = self.width-offset_left
        bar_height = 6

        health_percentage = self.health / self.max_health

        pygame.draw.rect(
            screen, (100, 0, 0),
            (self.x + offset_right, self.y - 10, bar_width, bar_height)
        )

        pygame.draw.rect(
            screen, (0, 200, 0),
            (self.x + offset_right, self.y - 10,
             bar_width * health_percentage, bar_height)
        )