from circleshape import CircleShape
from constants import PLAYER_RADIUS, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOOT_SPEED
import pygame
from shot import Shot


class Player(CircleShape):
    def __init__(self, x, y,):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cool = 0

    # in the player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def rotate (self,dt):
        self.rotation += dt * PLAYER_TURN_SPEED
    
    def update(self, dt):
        self.cool -= dt
        keys = pygame.key.get_pressed()
        moved = False

        if keys[pygame.K_a]:
            self.rotate(-dt)
            moved = True
        if keys[pygame.K_d]:
            self.rotate(dt)
            moved = True

        if keys[pygame.K_w]:
            self.rotate(dt)
            moved = True

        if keys[pygame.K_s]:
            self.move(-dt)
            moved = True

        if keys[pygame.K_SPACE]:
            self.shoot(dt)
            moved = True

        if not moved:
            self.move(dt * 0.1)


    def move(self, dt):
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    # player.py (Python)
    def shoot(self):
        if self.cool > 0:
            return
        else:
            shot = Shot(self.position.x, self.position.y)
            direction = pygame.Vector2(0, 1).rotate(self.angle)
            shot.velocity = direction * PLAYER_SHOOT_SPEED
            self.shots_group.add(shot)
            self.cool = PLAYER_SHOOT_SPEED




    



