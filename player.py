from circleshape import CircleShape
from constants import PLAYER_RADIUS, LINE_WIDTH, PLAYER_SHOT_SPEED, PLAYER_TURN_SPEED, PLAYER_SPEED, PLAYER_SHOT_COOLDOWN_SECONDS
import pygame
from shot import Shot

class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0.0
        self.shot_timer = 0.0  # Timer to control shooting rate

    def triangle(self) -> list[pygame.Vector2]:
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)


    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt


    def shoot(self):
        if self.shot_timer > 0:
            return  # If the shot timer is still active, do not shoot
        self.shot_timer = PLAYER_SHOT_COOLDOWN_SECONDS  # Reset the shot timer
        #Creates a new Shot at the current position of the player.
        shot = Shot(self.position.x, self.position.y)
        #Sets the shot's .velocity attribute:
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOT_SPEED

    
    def update(self, dt: float) -> None:
        self.shot_timer -= dt  # Decrease the shot timer by the elapsed time
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(-dt)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
        if keys[pygame.K_SPACE]:
            self.shoot()


    #move back and forth with w and s keys
    def move(self, dt: float) -> None:
        vector = pygame.Vector2(0, 1).rotate(self.rotation)
        rotated_vector = vector * dt * PLAYER_SPEED  # Adjust speed as needed
        self.position += rotated_vector

