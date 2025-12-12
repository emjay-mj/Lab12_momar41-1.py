import sys
import pygame

from settings import Settings
from ship import Ship
from bullet import Bullet


"""
Spaceship simulator 2d

Mujahid Omar

This program respositions the chapter 12 to turn the spaceship to
the right. ship moves up and down with borders. and the bullets 
fire travel to the right.

Use W/S keys to move up and down


"""

class AlienInvasion:


    def __init__(self):
        "initializes game and creates game resources"

        pygame.init()
        self.clock = pygame.time.Clock()

        self.settings = Settings()

        self.screen = pygame.display.set_mode((self.settings.screen_width, self.settings.screen_height))
        pygame.display.set_caption("Alien Invasion")

        self.ship = Ship(self)
        self.bullets = pygame.sprite.Group()

        "Backround Color"
        self.bg_color = (230, 230, 230)
        

    
    def run_game(self):
        "Start the main game loop"

        while True:
            self._check_events()
            self.ship.update()
            self._update_bullets()
            self._update_screen()
            self.clock.tick(120)
            
            
    
    def _check_events(self):
        "respond to keypresses and mouse events"
        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    self._check_keydown_events(event)
                    
                elif event.type == pygame.KEYUP:
                    self._check_keyup_events(event)
        
    def _check_keydown_events(self, event):
        "respond to keypresses"
        if event.key == pygame.K_s:
            self.ship.moving_down = True
        elif event.key == pygame.K_w:
            self.ship.moving_up = True
        elif event.key == pygame.K_q:
            sys.exit()
        elif event.key == pygame.K_SPACE:
            self._fire_bullet()

    def _check_keyup_events(self, event):
        if event.key == pygame.K_s:
            self.ship.moving_down = False
        elif event.key == pygame.K_w:
            self.ship.moving_up = False
    
    def _fire_bullet(self):
        "create a new bullet and add it to the bullets group"
        if len(self.bullets) < self.settings.bullets_allowed:
            new_bullet = Bullet(self)
            self.bullets.add(new_bullet)



    def _update_bullets(self):
        #update bullets position
        self.bullets.update()

        #uses a copy of the bullet group or list because
        #length of the original changes. i think
        for bullet in self.bullets.copy():
                if bullet.rect.left >= self.screen.get_rect().right:
                    self.bullets.remove(bullet)

    def _update_screen(self):
        "update images on the screen and flip to the new screen"
        self.screen.fill(self.bg_color)    
        for bullet in self.bullets.sprites():
            bullet.draw_bullet()
        self.ship.blitme()
        pygame.display.flip()

if __name__ == "__main__":
    "make a game instance and run the game"

    ai = AlienInvasion()
    ai.run_game()

