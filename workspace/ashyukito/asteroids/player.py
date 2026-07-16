import pygame
from circleshape import CircleShape
from shot import Shot
from constants import PLAYER_RADIUS
from constants import PLAYER_TURN_SPEED
from constants import PLAYER_SPEED
from constants import LINE_WIDTH
from constants import PLAYER_SHOOT_SPEED
from constants import PLAYER_SHOOT_COOLDOWN_SECONDS
from constants import PLAYER_COOLDOWN_BETWEEN_DAMAGE

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, radius= PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0
        self.damage_cooldown = 0
        self.lives = 3
    
    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen: pygame.Surface):
        pygame.draw.polygon(
            screen, 
            "white", 
            self.triangle(),
            LINE_WIDTH
        )
    
    def rotate(self, dt: float):
        self.rotation += PLAYER_TURN_SPEED * dt
    
    def move(self, dt: float):
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def update(self, dt: float) -> None:
        self.shot_cooldown -= dt
        self.damage_cooldown -= dt
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(dt)
        if keys[pygame.K_d]:
            self.rotate(-dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()

    def shoot(self):
        if self.shot_cooldown > 0:
                return
        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
        shot = Shot(self.position.x, self.position.y)
        aiming = pygame.Vector2(0,1)
        rotated_direction = aiming.rotate(self.rotation)
        shot.velocity = rotated_direction * PLAYER_SHOOT_SPEED

    def take_damage(self):
        if self.damage_cooldown > 0:
            return
        self.damage_cooldown = PLAYER_COOLDOWN_BETWEEN_DAMAGE
        self.lives -= 1