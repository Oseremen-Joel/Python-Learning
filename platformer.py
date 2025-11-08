# Main file
import pygame, module

pygame.init()

pygame.display.set_caption("2D platformer")
window = pygame.display.set_mode((800, 800))
Background = module.Background("Back_2.jpg",window)

# Initialize player, power_manager, enemy_manager, camera, and level manager

level_manager = module.LevelManager()
camera = module.Camera(window.get_width(), window.get_height(), 4000, 1000)
Game = module.Game(window, level_manager, camera)
Game.level_manager = level_manager
keybinds = module.KeyBinds()

# width,height, pos, max vel,colour

# Initialize LevelManager and set the first level

power_manager = module.PowerManager()
enemy_manager = module.EnemyManager()
platform_manager = module.PlatformManager()
background_manager = module.BackgroundManager(window)

# Create and add a level (e.g., level with id 1)
for id in range(1,3):
    level = module.Level(level_id=id, enemy_manager=enemy_manager, power_manager=power_manager, platform_manager=platform_manager,background_manager=background_manager,game=Game)
    level_manager.add_level(level)

# Run the Game

Game.Menu()




"""
Enemies & AI:
Add different enemy types with simple AI—patrolling platforms, chasing the player, or shooting projectiles. This gives the player challenges beyond navigation.

Health & Lives:
Implement a health system or lives counter so that colliding with enemies or hazards reduces health. You can also add health power-ups or checkpoints.

Collectibles & Scoring:
Include coins, gems, or other collectibles that increase the player's score or unlock bonus levels. You could also integrate leaderboards or achievement systems.

Moving Platforms & Environmental Hazards:
Add moving platforms, disappearing platforms, spikes, lava, or other hazards to vary gameplay and challenge the player’s timing and strategy.

Power-Ups & Abilities:
Beyond mushrooms and coins, consider power-ups like speed boosts, temporary invincibility, double jumps, or gliding. These can add variety and strategic depth.

Level Design & Secret Areas:
Create multiple levels with different themes and obstacles. Secret areas, alternate routes, and hidden collectibles can make exploration rewarding.

Dynamic Camera & Parallax Scrolling:
Enhance the visual feel with a camera that smoothly follows the player and parallax scrolling backgrounds to create depth.

Sound & Music:
Incorporate background music, sound effects for jumping, collecting items, and enemy interactions. Audio can significantly improve the game’s atmosphere.

Visual Effects & Animations:
Add animations for the player (running, jumping, idle) and for enemies. Particle effects (e.g., when collecting items or when enemies are defeated) can also boost visual appeal.

Story & Theme:
Give your game a narrative or unique theme to engage players further. Even a light story or quirky characters can set your game apart.
"""