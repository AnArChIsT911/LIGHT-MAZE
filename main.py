"""
Main game entry point.
"""
import pygame
import sys
import config
from game import assets
from game.state import GameState
from game.scenes.base import SceneManager
from game.scenes.menu import MenuScene


class Game:
    """Main game controller."""
    
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        pygame.display.set_icon(pygame.image.load(str(assets.LOGO)).convert_alpha())
        pygame.display.set_caption(config.SCREEN_CAPTION)
        self.clock = pygame.time.Clock()
        
        # Game state
        self.game_state = GameState()
        
        # Scene management
        initial_scene = MenuScene(self.game_state)
        self.scene_manager = SceneManager(initial_scene)
        
        self.running = True
    
    def handle_events(self):
        """Process pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            self.scene_manager.handle_event(event)
    
    def update(self):
        """Update game logic."""
        dt = self.clock.tick(config.FPS) / 1000.0  # Convert to seconds
        
        if not self.game_state.is_paused:
            self.scene_manager.update(dt)
        
        self.game_state.is_running = self.running
    
    def draw(self):
        """Draw game."""
        self.scene_manager.draw(self.screen)
        pygame.display.flip()
    
    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
        
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
