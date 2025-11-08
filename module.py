from typing import Any
import pygame,json, os

class Game:
    def __init__(self, window, level_manager, camera):
        self.window = window
        self.clock = pygame.time.Clock()
        self.running = False
        self.menu = True
        self.level_manager = level_manager
        self.camera = camera
        self.dt = 0
        self.freeze_flags = set()  # e.g., {"player", "enemies", "platforms"}
        self.freeze_timer = 0
        self.paused = False
        self.pause_reason = None  # Could be "paused", "hit", "menu", etc.
        # ... other setup

    def pause(self, reason=None):
        self.paused = True
        self.pause_reason = reason or "Paused"

    def unpause(self):
        self.paused = False
        self.pause_reason = None

    def toggle_pause(self):
        if self.paused and self.pause_reason == "Paused":
            self.unpause()
        elif not self.paused:
            self.pause("Paused")
    def freeze(self, freeze_mask, duration_ms):
        """Freeze parts of the game for a time. `freeze_mask` is a set: {'player', 'enemies'} etc."""
        self.freeze_flags = freeze_mask
        self.freeze_timer = pygame.time.get_ticks() + (duration_ms/1000)

    def is_frozen(self):
        return self.freeze_timer > 0

 
        
    def RedrawGameWin(self):

        if self.paused and self.pause_reason == "Paused":
            font = pygame.font.SysFont(None, 60)
            text_surface = font.render(self.pause_reason, True, (255, 255, 255))
            self.window.blit(text_surface, (self.window.get_width() // 2 - text_surface.get_width() // 2,
                                        self.window.get_height()  // 2 - text_surface.get_height() // 2))
            return
        
        self.window.fill((0, 0, 0))
        
        # Get the current level from level_manager
        level = self.level_manager.get_current_level()
        
        # Draw Level platforms with the camera offset
        level.Draw(self)

    def update(self, dt):
        level = self.level_manager.get_current_level()  
        player = level.player
        # If paused, don't update anything (except maybe pause timer)
       
        if not self.paused:
            # normal game update stuff below
            
            self.camera.update(player)
            level.update(dt,self)
            self.RedrawGameWin()
            # Update enemies, objects, etc.
        else:
            if self.pause_reason == "Paused":
            # This is a true player-initiated pause — freeze everything
                pass
            elif self.pause_reason == "Hit":
            # Allow things like player flickering or temporary effects
                player.Update(dt, level, self.camera, self)
            elif self.pause_reason == "Win":
            # Allow things like player flickering or temporary effects
                player.Update(dt, level, self.camera, self)
            


    def respawn_at_checkpoint(self):
        level = self.level_manager.get_current_level() 
        level.reset_nonpersistent_entities()
        level.respawn_player()

        
       
    def Run(self):
        self.running = True
        self.menu = False
        level = self.level_manager.get_current_level() 
        level.spawn_entities()
        while self.running:
            dt = self.clock.tick(60) / 1000  # dt in seconds (60 FPS target)
            self.dt = dt

            # Handle freeze expiration
            if self.freeze_flags and pygame.time.get_ticks() > self.freeze_timer:
                self.freeze_flags.clear()

            
            for event in pygame.event.get(): 
                if event.type == pygame.USEREVENT + 1:
                    self.respawn_at_checkpoint()
                    pygame.time.set_timer(pygame.USEREVENT + 1, 0)  # stop timer
                if event.type == pygame.QUIT: 
                    self.running = False 
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_x:
                        self.running = False
                    elif event.key == pygame.K_ESCAPE:
                        self.toggle_pause()
            
            level = self.level_manager.get_current_level()  # Get the current level from level_manager
            player = level.player
            # Discrete actions (e.g., keybind events)
            keys = pygame.key.get_pressed() 
          
            if player.control_enabled:
                if keys[pygame.K_SPACE]:
                    if player.state == "ground":
                        player.Jump()
                    
                    elif player.wall_jump_ready:
                        player.WallJumpAction()

                if keys[pygame.K_DOWN]:
                    if player.touching == "warp_pipe":
                        player.current_platform.Warp(player,self)
                    

                if keys[pygame.K_RIGHT]:
                
                    player.Accelerate(dt, 'right')
                elif keys[pygame.K_LEFT]:
                    
                    player.Accelerate(dt, 'left')
                else:
                    player.ApplyFriction(dt)

            # Update player, power_manager, and enemy_manager
            self.update(dt)

            # Redraw and update display

           
            
            
            pygame.display.update()

        self.Menu()

    def Menu(self):
        level = self.level_manager
        Keys = list(level.levels.keys())  # Get level keys as a list
        index = 0  # Track selected level

        font = pygame.font.Font(None, 40)
        self.menu =  True
        while self.menu:
            self.window.fill((30, 30, 30))  # Dark background

            # Draw title
            title = font.render("Select a Level", True, (255, 255, 255))
            self.window.blit(title, (self.window.get_width() // 2 - title.get_width() // 2, 50))

            # Draw level options
            for i, ID in enumerate(Keys):  # Use `Keys` list to get level IDs
                color = (0, 255, 0) if i == index else (255, 255, 255)  # Highlight selected level
                text = font.render(f"Level {ID}", True, color)
                self.window.blit(text, (self.window.get_width() // 2 - text.get_width() // 2, 150 + i * 50))
            
            pygame.display.update()

            # Handle user input with event loop
            for event in pygame.event.get():
                if event.type == pygame.QUIT:  # Quit the game
                    pygame.quit()
                    
                elif event.type == pygame.KEYDOWN:  # Detect key presses
                    if event.key == pygame.K_DOWN:
                        index = (index + 1) % len(Keys)  # Move selection down
                    elif event.key == pygame.K_UP:
                        index = (index - 1) % len(Keys)  # Move selection up
                    elif event.key == pygame.K_RETURN:  # Select level
                        level.set_level(index+1)
                        self.Run()
                        return Keys[index]  # Return selected level ID
                    elif event.key == pygame.K_x:  # Quit when 'X' is pressed
                        pygame.quit()

def add_objects(json_file, level, object_type, object_list):
        """
        Adds a list of objects to a specific level and object type in a JSON file.

        :param json_file: The path to the JSON file.
        :param level: The level number (as a string).
        :param object_type: The type of objects to add (e.g., "platforms", "enemies").
        :param object_list: A list of objects to add.
        """
        # Load the JSON file
        with open(json_file, "r") as file:
            data = json.load(file)

        # Check if level exists
        if level not in data["levels"]:
            print(f"Level {level} does not exist in the JSON file.")
            return

        # Check if object type exists, if not, create it
        if object_type not in data["levels"][level]:
            data["levels"][level][object_type] = []

        # Extend the existing object list with the new objects

        data["levels"][level][object_type].extend(obj for obj in object_list if not(obj) in data["levels"][level][object_type] )

        # Save the modified JSON file
        with open(json_file, "w") as file:
            json.dump(data, file, indent=4)

        print(f"{len(object_list)} {object_type} added to level {level}!")
                        
class Player:
    def __init__(self, width, height, pos, max_velocity, color):
        self.SetupDimensions(width, height, pos, color)
        self.SetupPhysics(max_velocity)
        self.SetupState()
        self.SetupTimers()
        self.LoadSprites()

    def SetupDimensions(self, width, height, pos, color):
        self.hp = 1
        self.width = width 
        self.height = height 
        self.pos = pos  # pygame.Vector2
        self.spawn_pos = self.pos.copy()
        self.color = color
        self.rect = pygame.Rect(self.pos.x, self.pos.y, self.width, self.height)

    def SetupPhysics(self, max_velocity):
        self.velocity = pygame.Vector2(0, 0)
        self.max_velocity = max_velocity
        self.acceleration = 1100
        self.friction = 700
        self.gravity = 1200
        self.jump_power = -1000

    def SetupState(self):
        self.size = "Small"  # or "big"
        self.transforming = False  # For animation or delay
        self.on_ground = False
        self.touching = "air"
        self.state = "air"
        self.facing = "right"
        self.current_platform = None
        self.control_enabled = True

        self.wall_jump_ready = False
        self.wall_dir = 0
        self.wall_jump_cooldown_active = False
        self.wall_jump_cooldown_end = 0
        self.wall_jump_cooldown_duration = 100  # ms

        
        self.immune = False
        self.visible = True
        self.flicker_interval = 100  # ms between visibility toggles
        self.last_flicker_time = 0

        self.dead = False
        self.death_animation_active = False
        self.death_velocity = pygame.Vector2(0, 0)
        self.death_timer_start = 0
        self.death_duration = 3000  # in ms

        self.win = False
        self.win_animation_active = False
        self.win_velocity = pygame.Vector2(0, 0)
     

        


    def SetupTimers(self):
        self.spawn_time = pygame.time.get_ticks()
        self.spawn_delay = 300

        self.immune_start_time = pygame.time.get_ticks()
        self.immune_duration = 3000

        self.warping = False
        self.warp_timer = 0
        self.warp_destination = None
        self.control_enabled = True
        self.warp_direction = None  # "down", "up", etc.


    def LoadSprites(self):
        def load_scaled(name, size):
            return pygame.transform.scale(
                pygame.image.load(os.path.join("Sprites", name)).convert_alpha(),
                size
            )

        sprite_w, sprite_h = self.width, self.height

        self.sprites = {
            "Small": {
                "Idle": load_scaled("Small_Idle.png", (sprite_w, sprite_h)),
                "Jump": load_scaled("Small_Jump.png", (sprite_w, sprite_h)),
                "Run": [load_scaled(f"Small_Run{i+1}.png", (sprite_w, sprite_h)) for i in range(3)],
            },
            "Big": {
                "Idle": load_scaled("Big_Idle.png", (sprite_w, sprite_h)),
                "Jump": load_scaled("Big_Jump.png", (sprite_w, sprite_h)),
                "Run": [load_scaled(f"Big_Run{i+1}.png", (sprite_w, sprite_h)) for i in range(3)],
            },
            "Death": load_scaled("Death.png", (sprite_w, sprite_h)),
        }

        self.current_sprite = self.sprites[self.size]["Idle"]

        self.animation_index = 0
        self.animation_speed = 0.07
        self.animation_timer = 0

    def TransformToBig(self):
        if self.size == "Big":
            return
        print("Transformed to Big Mario!")
        self.size = "Big"
        self.height *= 1.5
        self.width *= 1.5
        self.hp += 1
        self.rect.height = int(self.height)
        self.LoadSprites()  # Reload with big sprites
        self.immune = True
        self.immune_start_time = pygame.time.get_ticks()


    def Update(self, dt, level, camera, game):
        now = pygame.time.get_ticks()


        if not self.CanMove():
            return
        
        if game.pause_reason == "Hit":
            if pygame.time.get_ticks() - self.immune_start_time > 500:
                game.unpause()
            else:
                return
        
        if self.win:
            self.UpdateWinAnimation(game.dt)
            return
        
        if self.dead:
            self.UpdateDeathAnimation(game.dt)
            return

        if self.warping:
            self.warp_timer += game.dt
            if self.warp_timer < 1.5:
                # Slide player slowly into pipe
                self.pos.y += 1  # adjust speed/direction based on pipe
                self.rect.topleft = self.pos
            else:
                # Warp to destination
                self.pos = self.warp_destination.pos.copy() + pygame.Vector2(0, -self.rect.height)
                self.rect.topleft = self.pos
                self.warping = False
                self.control_enabled = True
                print("Player finished warping.")

            return
        

        
        self.HandlePhysics(dt)
        self.MoveAndCollide(level, game)
        self.UpdatePosition(camera)
        self.UpdateAnimation(dt)
        self.UpdateImmunity()


    def CanMove(self):
        now = pygame.time.get_ticks()
        delay = now - self.spawn_time
        return delay >= self.spawn_delay

    
    def UpdateImmunity(self):
        if self.immune:
            now = pygame.time.get_ticks()
            if now - self.immune_start_time >= self.immune_duration:
                self.immune = False
                self.visible = True
            else:
                if now - self.last_flicker_time >= self.flicker_interval:
                    self.visible = not self.visible
                    self.last_flicker_time = now


    def HandlePhysics(self, dt):
        if not self.on_ground:
            self.velocity.y += self.gravity * dt

        if abs(self.velocity.x) < 10:
            self.wall_jump_cooldown_active = False

    def MoveAndCollide(self, level, game):
        platforms = level.platform_manager.platforms
        power_manager = level.power_manager

        # Predict position based on current velocity and time
        predicted_x = self.pos.x + self.velocity.x * game.dt
        predicted_y = self.pos.y + self.velocity.y * game.dt

        predicted_rect = pygame.Rect(round(predicted_x), round(predicted_y), self.rect.width, self.rect.height)

        corrected_rect, corrected_velocity = self.ResolveCollisions(predicted_rect, level, power_manager, game)

        # Actually update position using corrected rect
        self.pos.x = corrected_rect.x
        self.pos.y = corrected_rect.y
        self.velocity = corrected_velocity

        self.on_ground = self.CheckOnGround(platforms)
        self.state = "ground" if self.on_ground else "air"


    def ResolveCollisions(self, predicted_rect, level, power_manager, game):
        corrected_rect = predicted_rect.copy()
        corrected_velocity = self.velocity.copy()

        self.wall_jump_ready = False
        self.wall_dir = 0

        for platform in level.platform_manager.platforms:
            if corrected_rect.colliderect(platform.rect):
                overlap_x, overlap_y = self.CalculateOverlap(corrected_rect, platform.rect)

                if abs(overlap_x) < abs(overlap_y):
                    corrected_rect.x -= overlap_x
                    corrected_velocity.x = 0
                    self.touching = "platform"
                    if overlap_x > 0:
                        self.wall_jump_ready = True
                        self.wall_dir = -1
                    elif overlap_x < 0:
                        self.wall_jump_ready = True
                        self.wall_dir = 1
                else:
                    corrected_rect.y -= overlap_y
                    corrected_velocity.y = 0
                    if overlap_y > 0:
                        self.on_ground = True
                        if isinstance(platform, WarpPipe):
                            self.touching = "warp_pipe"
                            self.current_platform = platform
                        else:
                            self.touching = "platform"
                    elif overlap_y < 0 and isinstance(platform, ItemBlock):
                        platform.spawn_item(power_manager)

        for enemy in level.enemy_manager.enemies:
            if corrected_rect.colliderect(enemy.rect) and enemy.active:
                self.ResolveEnemyCollision(corrected_rect, corrected_velocity, enemy, game)

        return corrected_rect, corrected_velocity

    def CalculateOverlap(self, rect1, rect2):
        overlap_left = rect1.right - rect2.left
        overlap_right = rect2.right - rect1.left
        overlap_top = rect1.bottom - rect2.top
        overlap_bottom = rect2.bottom - rect1.top

        overlap_x = overlap_left if overlap_left < overlap_right else -overlap_right
        overlap_y = overlap_top if overlap_top < overlap_bottom else -overlap_bottom

        return overlap_x, overlap_y

    def ResolveEnemyCollision(self, corrected_rect, corrected_velocity, enemy, game):
        overlap_top = corrected_rect.bottom - enemy.rect.top
        overlap_bottom = enemy.rect.bottom - corrected_rect.top

        if self.velocity.y > 0 and overlap_top < 10:
            corrected_velocity.y = self.jump_power * 0.7  # Bounce up
            enemy.active = False
            
        else:
            if not self.immune:
                self.Hit(game)

    def UpdateAnimation(self, dt):
        if abs(self.velocity.x) > 5 and self.on_ground:
            self.animation_timer += dt
            if self.animation_timer >= self.animation_speed:
                self.animation_timer = 0
                self.animation_index = (self.animation_index + 1) % len(self.sprites[self.size]["Run"])
                self.current_sprite = self.sprites[self.size]["Run"][self.animation_index]
        elif not self.on_ground:
            self.current_sprite = self.sprites[self.size]["Jump"]
        else:
            self.current_sprite = self.sprites[self.size]["Idle"]

    def UpdatePosition(self, camera):
        self.pos.x = max(0, min(self.pos.x, camera.world_width - self.rect.width))
        self.rect.x = round(self.pos.x)
        self.rect.y = round(self.pos.y)

      

        if self.velocity.x < 0:
            self.facing = 'left'
        elif self.velocity.x > 0:
            self.facing = 'right'

    def Draw(self, window, camera):
        if not self.visible and not self.dead:
            return

      
        self.rect = pygame.Rect(self.pos.x,self.pos.y,self.width,self.height)
        adjusted_pos = camera.apply(self.rect)
        flipped = self.facing == "left"

        if self.dead:
            sprite = self.sprites["Death"]
        else:
            sprite = pygame.transform.flip(self.current_sprite, flipped, False)

        window.blit(sprite, adjusted_pos.topleft)
        pygame.draw.rect(window, (255, 0, 0), adjusted_pos, 2)


    def Accelerate(self, dt, direction):
        if direction == 'right':
            self.velocity.x += self.acceleration * dt
            self.velocity.x = min(self.velocity.x, self.max_velocity)
        elif direction == 'left':
            self.velocity.x -= self.acceleration * dt
            self.velocity.x = max(self.velocity.x, -self.max_velocity)

    def ApplyFriction(self, dt):
        if self.velocity.x > 0:
            self.velocity.x = max(self.velocity.x - self.friction * dt, 0)
        elif self.velocity.x < 0:
            self.velocity.x = min(self.velocity.x + self.friction * dt, 0)

    def Jump(self):
        if self.state == "ground":
            self.state = "air"
            self.touching = "air"
            self.velocity.y = self.jump_power
            self.on_ground = False

    def WallJumpAction(self):
        current_time = pygame.time.get_ticks()
        if self.wall_jump_cooldown_active and current_time < self.wall_jump_cooldown_end:
            return

        self.velocity.y = self.jump_power // 1.5
        self.velocity.x = self.wall_dir * self.max_velocity * 1.8

        self.wall_jump_cooldown_active = True
        self.wall_jump_cooldown_end = current_time + self.wall_jump_cooldown_duration
        self.wall_jump_ready = False

    def Spawn(self, platforms):
        self.death_animation_active = False
        self.velocity = pygame.Vector2(0, 0)
        self.death_velocity = pygame.Vector2(0, 0)
        self.pos = self.spawn_pos.copy()
        self.rect.topleft = self.spawn_pos.copy()
        self.spawn_time = pygame.time.get_ticks()
        self.on_ground = self.CheckOnGround(platforms)
        self.state = "ground" if self.on_ground else "air"
        print(f"Player spawned at: {self.pos}, on_ground: {self.on_ground}")
        self.dead = False
        self.hp = 1

    def Win(self):
        self.win = True
        self.win_animation_active = True
        self.win_velocity = pygame.Vector2(0, 0)  # Initial upward force
       
       
    def UpdateWinAnimation(self, dt):
        self.death_velocity.y += self.gravity * dt
        self.pos.y += self.death_velocity.y * dt
        self.rect.y = round(self.pos.y)

        if pygame.time.get_ticks() - self.death_timer_start > self.death_duration:
            print("Death animation complete — reset or game over here.")
            self.death_animation_active = False
            self.death_velocity = pygame.Vector2(0, 0)
            self.death_timer_start = 0


    def Hit(self, game):
        if self.immune or self.dead:
            return
        # Normal hit behavior
        self.hp -= 1
        if self.hp <= 0:
            self.Die(game)
        else:
            if self.size == "Big":
                self.size = "Small"
                self.width //= 1.5
                self.height //= 1.5
                self.rect.height = int(self.height)
                self.LoadSprites()
            self.immune = True
            self.immune_start_time = pygame.time.get_ticks()
            game.pause("Hit")


    def Die(self, game):
        self.dead = True
        self.death_animation_active = True
        self.death_velocity = pygame.Vector2(0, -600)  # Initial upward force
        self.death_timer_start = pygame.time.get_ticks()
        pygame.time.set_timer(pygame.USEREVENT + 1, self.death_duration + 2000)  # delay respawn
       

    def UpdateDeathAnimation(self, dt):
        self.death_velocity.y += self.gravity * dt
        self.pos.y += self.death_velocity.y * dt
        self.rect.y = round(self.pos.y)

        if pygame.time.get_ticks() - self.death_timer_start > self.death_duration:
            print("Death animation complete — reset or game over here.")
            self.death_animation_active = False
            self.death_velocity = pygame.Vector2(0, 0)
            self.death_timer_start = 0
            
            # Reset level, reload, or trigger game over here

    def RespawnAt(self, pos):
        self.awaiting_respawn = False
        self.death_animation_active = False
        self.velocity = pygame.Vector2(0, 0)
        self.pos = pygame.Vector2(pos.x, pos.y)
        self.rect.topleft = self.pos
        self.dead = False
        self.hp = 1
        self.immune = True
        self.immune_start_time = pygame.time.get_ticks()
        self.spawn_time = pygame.time.get_ticks()  # delay movement
        self.on_ground = False
        self.state = "air"
        print(f"Respawned at: {self.pos}")


    def CheckOnGround(self, platforms):
        self.rect.y += 1
        on_ground = any(self.rect.colliderect(p.rect) for p in platforms)
        self.rect.y -= 1
        return on_ground
    
    def slide_down_flag(self, flag_top_pos):
        self.rect.midtop = flag_top_pos
        self.animation = "sliding"
        self.win_velocity = pygame.Vector2(0,2)

    def walk_off_screen(self,game):
        self.animation = "walking"
        self.velocity = pygame.Vector2(6,0) # walking speed
        self.control_enabled = False

class KeyBinds:
    def __init__(self):
        self.keys = {}

    def add_key(self, key, function, delay):
        self.keys[key] = {
            'function': function,
            'delay': delay,
            'last_time': 0 
        }
    
    def press(self, keys_pressed):
        for key, binding in self.keys.items():
            if keys_pressed[key]:  
                current_time = pygame.time.get_ticks()
                if current_time - binding['last_time'] > binding['delay']:
                    binding['function']()  
                    binding['last_time'] = current_time 

class PlatformManager:
    def __init__(self):
        self.platforms = []
    def add(self, platform):
        self.platforms.append(platform)

    def clear(self):
        self.platforms = []
        
    def draw(self, window, camera):
        for platform in self.platforms:
          platform.draw(window, camera)



class Platform:
    def __init__(self, x, y, width, height):
        self.rect = pygame.Rect(x, y, width, height)
        self.color = (150, 150, 150)

        
        self.sprites = {
            "Normal": pygame.transform.scale(
                pygame.image.load(os.path.join("Sprites", "Block2.png")).convert_alpha(),
                (self.rect.width, self.rect.height)
                ),
            }

        self.current_sprite = self.sprites["Normal"]

    def resize_sprite(self, new_width, new_height):
        """Dynamically resizes all sprites."""
        self.sprites["Normal"] = pygame.transform.scale(self.sprites["Normal"], (new_width, new_height))
        

    
    def draw(self, window, camera):
        adjusted_rect = camera.apply(self.rect)
        window.blit(self.current_sprite, adjusted_rect.topleft)
          # Draw hitbox for debugging


class ItemBlock(Platform):
    def __init__(self, x, y, width, height, item_type):
        super().__init__(x, y, width, height)
        self.item_type = item_type  # e.g., "coin" or "powerup"
        self.is_active = True       # Block can only spawn once
        self.color = (255, 223, 0)    # Gold

    def spawn_item(self, power_manager):
        """
        Spawn a power-up based on the item_type.
        Pass the current level and power_manager so the spawned
        power-up can be added to the manager.
        """
        if self.is_active:
            if self.item_type == "coin":
                # Create a Coin power-up at a position relative to the block.
                coin_position = pygame.Vector2(self.rect.x + 20, self.rect.y - 30)
                coin = Coin(coin_position)  # Uses default color and duration in Coin class.
                power_manager.add(coin)
            elif self.item_type == "powerup":
                # Create a Mushroom power-up.
                powerup_position = pygame.Vector2(self.rect.x + 80, self.rect.y - 50)
                mushroom = Mushroom(powerup_position)
                power_manager.add(mushroom)
            
            self.is_active = False
            

    def draw(self, window, camera):
        if self.is_active == False:
            self.color = (150,150,150)
        adjusted_rect = camera.apply(self.rect)
        pygame.draw.rect(window, self.color, adjusted_rect)

class WarpPipe(Platform):
    def __init__(self, x, y, width, height, pipe_id=None):
        super().__init__(x, y, width, height)
        self.color = (0, 255, 0)
        self.rect = pygame.Rect(x, y, width, height)
        self.pos = pygame.Vector2(x, y)
        self.pipe_id = pipe_id
        self.destination = None  # To be linked later

        self.sprites = {
            "Normal": pygame.transform.scale(
                pygame.image.load(os.path.join("Sprites", "Pipe.png")).convert_alpha(),
                (width, height)),
        }
        self.current_sprite = self.sprites["Normal"]

    def set_destination(self, dest_pipe):
        self.destination = dest_pipe

    def Warp(self, player, game):
        if not self.destination:
            return

        # Disable control + set animation flags
        player.warping = True
        player.control_enabled = False
        player.warp_direction = "down"
        player.warp_timer = 0
        player.warp_destination = self.destination
        game.freeze({'enemies', 'backgrounds', 'powers'}, 1000)

        




class Level:
    def __init__(self,level_id,enemy_manager,power_manager,platform_manager,background_manager,game):
        # Create a list of Platform instances
        self.level_id = level_id
        self.enemy_manager = enemy_manager
        self.power_manager = power_manager
        self.platform_manager = platform_manager
        self.background_manager = background_manager
        self.player =  None
        self.last_checkpoint = None
        self.winning = False
        self.game = game
        self.checkpoints = []
        

    def load_from_json(self):
        """Load level data from a JSON file."""
      
        with open("levels.json", "r") as file:
            data = json.load(file)

        
        level_data = data["levels"].get(str(self.level_id))
       
        if not level_data:
            print(f"Level {self.level_id} not found in JSON!")
            return
        
        
        for background_data in level_data["backgrounds"]:
            self.background_manager.add(Background(background_data,self.background_manager.window))
            
            

        # Load platforms
        for platform_data in level_data["platforms"]:
            x, y, width, height, type = platform_data["x"], platform_data["y"], platform_data["width"], platform_data["height"], platform_data["type"]
            if type:
                self.platform_manager.add(ItemBlock(x, y, width, height,type))
            else:
                self.platform_manager.add(Platform(x, y, width, height))
        
       
                # First: create all pipes
        warp_pipes_by_id = {}
        for warp_data in level_data["warp_pipes"].values():
            pipe = WarpPipe(warp_data["x"], warp_data["y"], warp_data["width"], warp_data["height"], warp_data.get("id"))
            self.platform_manager.add(pipe)
            warp_pipes_by_id[pipe.pipe_id] = pipe

        # Second: link destination pipes
        for warp_data in level_data["warp_pipes"].values():
            src_pipe = warp_pipes_by_id.get(warp_data["id"])
            dest_id = warp_data.get("destination")
            if src_pipe and dest_id:
                src_pipe.set_destination(warp_pipes_by_id.get(dest_id))


        # Load enemies
        for enemy_data in level_data["enemies"]:
            width, height, pos, color, velocity = enemy_data["width"], enemy_data["height"], enemy_data["pos"], enemy_data["color"], enemy_data["velocity"]
            self.enemy_manager.add(Enemy(width, height, pygame.Vector2(pos["x"],pos["y"]), (color["r"], color["g"], color["b"]),pygame.Vector2(velocity["x"],velocity["y"])))  
        
        for checkpoint_data in level_data["checkpoints"]:
            width, height = checkpoint_data["width"], checkpoint_data["height"]
            pos = pygame.Vector2(checkpoint_data["pos"]["x"], checkpoint_data["pos"]["y"])
            checkpoint_type = checkpoint_data["checkpoint_type"]

            if checkpoint_type == "finish":
                self.checkpoints.append(FinishFlag(width, height, pos))
            else:
                self.checkpoints.append(Checkpoint(width, height, pos, checkpoint_type))


        player_data = level_data["player"]
        width, height, pos, color, max_velocity = player_data["width"], player_data["height"], player_data["spawn_pos"], player_data["color"], player_data["max_velocity"]
        self.player = Player(width, height, pygame.Vector2(pos["x"],pos["y"]), max_velocity, (color["r"], color["g"], color["b"]))
        self.player.Spawn(self.platform_manager.platforms)



    def clear_entities(self):
        self.platform_manager.clear()
        self.enemy_manager.clear()
        self.power_manager.clear()
        self.checkpoints = []
        self.background_manager.clear()
        self.player = None
    def spawn_entities(self):
        self.load_from_json()
        

    def Draw(self, game):
        window = game.window
        camera = game.camera
        if not self.player.warping:
            self.background_manager.draw(window,camera)

            self.platform_manager.draw(window,camera)
            
            self.enemy_manager.draw(window,camera)
        
            self.power_manager.draw(window,camera)

            self.player.Draw(window,camera)
        else:
            self.background_manager.draw(window,camera)

            self.player.Draw(window,camera)

            self.platform_manager.draw(window,camera)
            
            self.enemy_manager.draw(window,camera)
        
            self.power_manager.draw(window,camera)

        
        for checkpoint in self.checkpoints:
            checkpoint.draw(window, camera)

        
            
    def update(self,dt,game):
        camera = game.camera
       


        if self.winning:
            self.update_win_sequence(dt, game)
            return  # stop normal update when winning

        if 'backgrounds' not in game.freeze_flags:
            self.background_manager.update(camera)

        if 'enemies' not in game.freeze_flags:
            self.enemy_manager.update(dt, self, camera)

        if 'powers' not in game.freeze_flags:
            self.power_manager.update(dt, self, camera)

        if 'player' not in game.freeze_flags:
            self.player.Update(dt, self, camera, game)

        # checkpoints probably don't need freezing
        for checkpoint in self.checkpoints:
            checkpoint.check_activation(self)


    def respawn_player(self):
        if self.last_checkpoint:
            print("Respawning at checkpoint:", self.last_checkpoint.pos)
            self.player.RespawnAt(self.last_checkpoint.pos)
        else:
            print("Respawning at default position.")
            self.player.Spawn(self.platform_manager.platforms)
    
    def reset_nonpersistent_entities(self):
        self.enemy_manager.clear()
        self.power_manager.clear()
   

        # Reload enemies and powerups from JSON only (not player or checkpoints)
        with open("levels.json", "r") as file:
            data = json.load(file)

        level_data = data["levels"].get(str(self.level_id))

        # Reload enemies
        for enemy_data in level_data["enemies"]:
            width, height, pos, color, velocity = (
                enemy_data["width"],
                enemy_data["height"],
                enemy_data["pos"],
                enemy_data["color"],
                enemy_data["velocity"],
            )
            self.enemy_manager.add(
                Enemy(
                    width,
                    height,
                    pygame.Vector2(pos["x"], pos["y"]),
                    (color["r"], color["g"], color["b"]),
                    pygame.Vector2(velocity["x"], velocity["y"]),
                )
            )

        # Optionally reload powerups similarly
        # (Add code if you need it)
    def update_win_sequence(self, dt, game):
        if self.win_stage == "slide":
            self.player.pos.y += self.player.win_velocity.y
            if self.player.rect.bottom >= self.checkpoints[-1].flag_base_y:
                self.win_stage = "walk"
                self.player.walk_off_screen(game)

        elif self.win_stage == "walk":
            self.player.pos.x += self.player.win_velocity.x
            if self.player.rect.left > game.camera.world_width:
                self.win_stage = "done"
                self.winning = False
                self.player.win = False



        
class LevelManager:
    def __init__(self):
        self.levels = {}  # Dictionary to store levels by ID
        self.current_level = None

    def add_level(self, level):
        """Add a level to the manager"""
        self.levels[level.level_id] = level

    def set_level(self, level_id):
        """Switch to a different level"""
        if self.current_level:
            self.current_level.clear_entities()  # Clean up previous level

        if level_id in self.levels:
            self.current_level = self.levels[level_id]
           
            
            
        else:
            print(f"Level {level_id} not found!")

    def get_current_level(self):
        """Returns the currently active level"""
        return self.current_level

            
class Camera:
    def __init__(self, screen_width, screen_height, world_width, world_height):
        # The camera_rect represents the viewport.
        self.camera_rect = pygame.Rect(0, 0, screen_width, screen_height)
        self.world_width = world_width
        self.world_height = world_height
        
        # Parameters for smooth movement (lerp) and dead zones
        self.lerp_speed = 0.1  
        self.dead_zone_width = 0  
        self.dead_zone_height = 0 

    def update(self, target):
        """
        Smoothly follow the target using lerp and dead zones in both directions.
        Applies a vertical offset so that the target appears lower.
        """
        
        # Desired center is based on the target's center, adjusted by vertical_offset.
        desired_center_x = target.rect.centerx
        desired_center_y = target.rect.centery 

        # Current camera center:
        current_center_x = self.camera_rect.centerx
        current_center_y = self.camera_rect.centery

        # Compute differences:
        diff_x = desired_center_x - current_center_x
        diff_y = desired_center_y - current_center_y

        # Only adjust if the target has moved outside the dead zone.
        if abs(diff_x) > self.dead_zone_width / 2:
            move_x = diff_x * self.lerp_speed
        else:
            move_x = 0

        if abs(diff_y) > self.dead_zone_height / 2:
            move_y = diff_y * self.lerp_speed
        else:
            move_y = 0

        # Update camera position:
        new_x = self.camera_rect.x + move_x
        new_y = self.camera_rect.y + move_y

        # Clamp to world boundaries:
        new_x = max(0, min(new_x, self.world_width - self.camera_rect.width))
        new_y = min(0, max(new_y,  self.camera_rect.height - self.world_height))

        self.camera_rect.x = new_x
        self.camera_rect.y = new_y 

    def apply(self, rect):
        """Adjust a rectangle's position by subtracting the camera offset."""
        return rect.move(-self.camera_rect.x, -self.camera_rect.y)

class PowerManager:
    def __init__(self):
        self.powerups = []

    def add(self, powerup):
        self.powerups.append(powerup)

    def clear(self):
        self.powerups = []

    def update(self, dt, level, camera):
        platforms = level.platform_manager.platforms
        player = level.player
        for powerup in self.powerups:
            if isinstance(powerup, Mushroom):
                powerup.update(dt, platforms, camera)
                
            else:
                powerup.update(dt)
            # Check if player collects the power-up.
            if player.rect.colliderect(powerup.rect) and powerup.active:
                powerup.apply(player)
        self.powerups = [p for p in self.powerups if p.active]

    def draw(self, window, camera):
        for powerup in self.powerups:
            if powerup.active:
                powerup.draw(window, camera)


class PowerUp:
    def __init__(self, pos, color, velocity, duration, size):
        self.pos = pos  # a pygame.Vector2 representing the world position
        self.color = color
        self.velocity = velocity
        self.duration = duration  # in milliseconds (None if permanent)
        self.active = True
        self.size = size  # a tuple (width, height)
        self.rect = pygame.Rect(int(pos.x), int(pos.y), size[0], size[1])
        
    def update(self, dt):
        # Decrease duration if temporary; if expired, deactivate.
        if self.duration is not None:
            self.duration -= dt * 1000  # dt in seconds, convert to ms
            if self.duration <= 0:
                self.active = False
        # For a generic power-up, we won't change position by default.
        # Subclasses (like mushrooms) will override this.
        
    def apply(self, player):
        # Base implementation simply deactivates the power-up.
        self.active = False

    def draw(self, window, camera):
        if self.active:
            # Default: draw as a circle.
            # We use the rect's top-left (adjusted by the camera) as the center.
            adjusted_rect = camera.apply(self.rect)
            # You might adjust the circle's center relative to the rect.
            pygame.draw.circle(window, self.color, adjusted_rect.center, self.size[0] // 2)


class Mushroom(PowerUp):
    def __init__(self,pos):
        super().__init__(pos, color=(0, 255, 0), velocity=pygame.Vector2(100, 0), duration=None, size=(35, 35))
        self.scale = 3.2
        self.gravity = 1200
        self.on_Ground = False
        self.pos = pygame.Vector2(pos)  # Ensure pos is a Vector2 for floating-point precision
        self.rect = pygame.Rect(int(self.pos.x), int(self.pos.y), self.size[0], self.size[1])
      

    def update(self, dt, platforms, camera):
        if self.duration is not None:
            self.duration -= dt * 1000
            if self.duration <= 0:
                self.active = False
      
        # Apply gravity if not on the ground
        if not self.on_Ground:
            self.velocity.y += self.gravity * dt

        # Update position using floating-point values
        self.pos.x += self.velocity.x * dt
        self.pos.y += self.velocity.y * dt

        # Create a predicted rect from the updated position (rounded for collision detection)
        predicted_rect = pygame.Rect(round(self.pos.x), round(self.pos.y), self.rect.width, self.rect.height)

        # Resolve collisions
        corrected_rect, corrected_velocity = self.resolve_collisions(predicted_rect, platforms)

        # Update position and velocity based on collision resolution
        # Preserve the fractional part by adjusting self.pos with the difference from corrected_rect
        dx = corrected_rect.x - predicted_rect.x
        dy = corrected_rect.y - predicted_rect.y
        self.pos.x += dx
        self.pos.y += dy
        self.velocity = corrected_velocity

        # Update the rect for rendering and future collisions
        self.rect.x = round(self.pos.x)
        self.rect.y = round(self.pos.y)

        # Check if on the ground
        self.on_Ground = self.check_on_ground(platforms)

        # Bounce off world boundaries
        if self.pos.x < 0 or self.pos.x > camera.world_width:
            self.velocity.x *= -1
            self.pos.x = max(0, min(self.pos.x, camera.world_width - self.rect.width))
            self.rect.x = round(self.pos.x)

    def resolve_collisions(self, predicted_rect, platforms):
        corrected_rect = predicted_rect.copy()
        corrected_velocity = self.velocity.copy()

        for platform in platforms:
            if corrected_rect.colliderect(platform.rect):
                # Calculate overlaps
                overlap_left = corrected_rect.right - platform.rect.left
                overlap_right = platform.rect.right - corrected_rect.left
                overlap_top = corrected_rect.bottom - platform.rect.top
                overlap_bottom = platform.rect.bottom - corrected_rect.top

                # Determine horizontal and vertical overlaps
                if abs(overlap_left) < abs(overlap_right):
                    overlap_x = overlap_left
                else:
                    overlap_x = -overlap_right

                if abs(overlap_top) < abs(overlap_bottom):
                    overlap_y = overlap_top
                else:
                    overlap_y = -overlap_bottom

                # Resolve along the axis with minimal penetration
                if abs(overlap_x) < abs(overlap_y):
                    corrected_rect.x -= overlap_x
                    corrected_velocity.x *= -1  # Reverse horizontal velocity on collision
                    
                    
                else:
                    
                    corrected_rect.y -= overlap_y
                    corrected_velocity.y = 0  # Stop vertical movement on collision
                    if overlap_y > 0:
                        self.on_Ground = True

        return corrected_rect, corrected_velocity

    def check_on_ground(self, platforms):
        # Slightly extend the check to detect ground contact more reliably
        self.rect.y += 1  # Move down 1 pixel to check for ground
        on_ground = any(self.rect.colliderect(p.rect) for p in platforms)
        self.rect.y -= 1  # Restore position
        return on_ground

    def apply(self, player):
        # For example, mushroom could increase the player's acceleration or size.
        player.TransformToBig()
        self.active = False

    def draw(self, window, camera):
        if self.active:
            # Draw as a rectangle (or use an image).
            adjusted_rect = camera.apply(self.rect)
            pygame.draw.rect(window, self.color, adjusted_rect)


class Coin(PowerUp):
    def __init__(self, pos, color=(255, 223, 0), duration=5000):
        # For coins, size can be fixed; velocity is zero.
        super().__init__(pos, color, pygame.Vector2(0, 0), duration, size=(34, 34))
        
    def update(self, dt):
        # For coins, we simply count down the duration.
        super().update(dt)
        # No movement: pos stays the same, so rect remains unchanged.
        self.rect.topleft = (int(self.pos.x), int(self.pos.y))
        
    def apply(self, player):
        # For example, increase player's coin count or score.
        player.coins += 1
        self.active = False

    def draw(self, window, camera):
        if self.active:
            # Draw as a circle.
            adjusted_rect = camera.apply(self.rect)
            pygame.draw.circle(window, self.color, adjusted_rect.center, self.size[0] // 2)


class EnemyManager:
    def __init__(self):
        self.enemies = []


    def add(self, enemy):
        self.enemies.append(enemy)

    def clear(self):
        self.enemies = []

    def update(self, dt, level, camera):
        platforms = level.platform_manager.platforms
        player = level.player
        for enemy in self.enemies:
            enemy.update(dt, platforms, camera)

            if player.rect.colliderect(enemy.rect) and enemy.active:
                enemy.attack(player)
        self.enemies = [enemy for enemy in self.enemies if enemy.active]


    def draw(self, window, camera):
        for enemy in self.enemies:
            if enemy.active:
                enemy.draw(window, camera)


class Enemy:
    def __init__(self, width, height, pos, color, velocity):
        self.width = width
        self.height = height
        self.pos = pos  # a pygame.Vector2
        self.rect = pygame.Rect(pos.x, pos.y, width, height)
        self.color = color
        self.active = True

        self.velocity = velocity
        
        self.gravity = 1200        # pixels per second²
        self.jump_power = -1400     # negative so that velocity.y is negative when jumping (moving up)
        self.state = "ground"
       
        self.on_Ground = False

        self.spawn_time = pygame.time.get_ticks()
        self.spawn_delay = 300
       

    def draw(self, window, camera):
        adjusted_player_rect = camera.apply(self.rect)
        pygame.draw.rect(window, self.color, adjusted_player_rect)

    def Jump(self):
        # Only jump if on the ground
        if self.state == "ground":
            self.state = "air"
            self.velocity.y = self.jump_power
            self.on_Ground = False
        
    def update(self, dt, platforms, camera):

        current_time = pygame.time.get_ticks()
       
        #  Wait for spawn cooldown before allowing movement
        if current_time - self.spawn_time < self.spawn_delay:
          
            return  # Skip updating movement

        if not self.on_Ground:
            self.velocity.y += self.gravity * dt

        self.pos.x += self.velocity.x * dt
        self.pos.y += self.velocity.y * dt

        # Create a predicted rect from the updated position (rounded for collision detection)
        predicted_rect = pygame.Rect(round(self.pos.x), round(self.pos.y), self.rect.width, self.rect.height)

        # Resolve collisions
        corrected_rect, corrected_velocity = self.resolve_collisions(predicted_rect, platforms)

        # Update position and velocity based on collision resolution
        # Preserve the fractional part by adjusting self.pos with the difference from corrected_rect
        dx = corrected_rect.x - predicted_rect.x
        dy = corrected_rect.y - predicted_rect.y
        self.pos.x += dx
        self.pos.y += dy
        self.velocity = corrected_velocity

        # Update the rect for rendering and future collisions
        self.rect.x = round(self.pos.x)
        self.rect.y = round(self.pos.y)
        
        self.on_Ground = self.check_on_ground(platforms)
  
        if self.on_Ground:
            self.state = "ground"
        else:
            self.state = "air"



        if self.pos.x < 0 or self.pos.x > camera.world_width:
            self.velocity.x *= -1
            self.pos.x = max(0, min(self.pos.x, camera.world_width - self.rect.width))
            self.rect.x = round(self.pos.x)

        
    def resolve_collisions(self, predicted_rect, platforms):
        # Predict the new rectangle position based on velocity.
        corrected_rect = predicted_rect.copy()
        corrected_velocity = self.velocity.copy()

        
        for platform in platforms:
            if corrected_rect.colliderect(platform.rect):
                # Calculate the overlap distances on both axes.
                overlap_left = corrected_rect.right - platform.rect.left
                overlap_right = platform.rect.right - corrected_rect.left
                overlap_top = corrected_rect.bottom - platform.rect.top
                overlap_bottom = platform.rect.bottom - corrected_rect.top

                # Determine horizontal overlap: positive means overlap amount,
                # but we want to know the direction too.
                if overlap_left < overlap_right:
                    overlap_x = overlap_left  # positive value: overlap from left side
                else:
                    overlap_x = -overlap_right  # negative value: overlap from right side

                # Determine vertical overlap.
                if overlap_top < overlap_bottom:
                    overlap_y = overlap_top
                else:
                    overlap_y = -overlap_bottom

                # Resolve along the axis with the smaller absolute overlap.
                if abs(overlap_x) < abs(overlap_y):
                    # Horizontal resolution.
                    corrected_rect.x -= overlap_x
                    corrected_velocity.x *= -1
                else:
                    # If resolving a vertical collision from above, we're on the ground.
                    corrected_rect.y -= overlap_y
                    corrected_velocity.y = 0
                    if overlap_y < 0:
                        corrected_velocity.y *= -1
                    else:
                        self.on_Ground = True

        return corrected_rect, corrected_velocity
    
    def check_on_ground(self, platforms):
        # Slightly extend the check to detect ground contact more reliably
        self.rect.y += 1  # Move down 1 pixel to check for ground
        on_ground = any(self.rect.colliderect(p.rect) for p in platforms)
        self.rect.y -= 1  # Restore position
        return on_ground
    
    def attack(self,player):
        print("Player attacked!")

class Checkpoint:
    def __init__(self,width,height, pos, checkpoint_type):
        self.width = width
        self.height = height
        self.pos = pos
        self.checkpoint_type = checkpoint_type
        self.activated = False  # Tracks if the checkpoint has been activated
        self.rect = pygame.Rect(self.pos.x,self.pos.y,self.width,self.height)

        self.sprites = {
            "normal": pygame.transform.scale(
                pygame.image.load(os.path.join("Sprites", "Block2.png")).convert_alpha(),
                (self.rect.width, self.rect.height)
                ),
             "finish": pygame.transform.scale(
                pygame.image.load(os.path.join("Sprites", "FlagPole.png")).convert_alpha(),
                (self.rect.width, self.rect.height)
                ),
            }

        self.current_sprite = self.sprites[checkpoint_type]

    def resize_sprite(self, new_width, new_height):
        """Dynamically resizes all sprites."""
        self.sprites["normal"] = pygame.transform.scale(self.sprites["normal"], (new_width, new_height))
        self.sprites["finish"] = pygame.transform.scale(self.sprites["finish"], (new_width, new_height))


    def check_activation(self, level):
        player = level.player
        if self.rect.colliderect(player.rect):
            if not self.activated:
                print("Checkpoint activated at", self.pos)
            self.activated = True
            if self.checkpoint_type == "normal":
                level.last_checkpoint = self
            return True
        return False

    def draw(self, window, camera):
        
        checkpoint_color = (255, 255, 0) if self.checkpoint_type == "normal" else (255, 0, 255)
        if self.activated:
            checkpoint_color = (0,255,0) 
        adjusted_rect = camera.apply(self.rect)
        window.blit(self.current_sprite, adjusted_rect.topleft)
        pygame.draw.rect(window, checkpoint_color, adjusted_rect,2)

class FinishFlag(Checkpoint):
    def __init__(self, width, height, pos):
        super().__init__(width, height, pos, "finish")
        self.flag_base_y = pos.y + height - 10  # adjust for stopping slide near base

    def check_activation(self, level):
        player = level.player
        if self.rect.colliderect(player.rect) and not self.activated and player.rect.centerx> self.rect.centerx:
            print("Finish flag reached at", self.pos)
            self.activated = True
            level.winning = True
            level.win_stage = "slide"
            player.control_enabled = False
            player.slide_down_flag(self.rect.midtop)
           

            
            return True
        return False



class BackgroundManager:
    def __init__(self, window):
        self.backgrounds = []
        self.window = window
        self.index = 0  # Track the current background

    def add(self, background):
        """Add a background to the manager."""
        self.backgrounds.append(background)

    def ensure_minimum_backgrounds(self):
        """Duplicate backgrounds if there are less than 3."""
        while len(self.backgrounds) < 3:
            last_bg = self.backgrounds[-1]
            self.backgrounds.append(Background(last_bg.path,self.window))  # Duplicate last background

    def clear(self):
        """Clear all backgrounds."""
        self.backgrounds = []
        self.index = 0

    def update(self, camera):
        """Update background position based on the camera."""
        for bg in self.backgrounds:
            bg.update(camera)

    def draw(self, window, camera):
        """Draw three backgrounds to handle both forward and backward scrolling."""
        if not self.backgrounds:
            return
    
        self.ensure_minimum_backgrounds()
        
        # Get three backgrounds: previous, current, next
        bg1 = self.backgrounds[self.index]
        bg2 = self.backgrounds[(self.index + 1) % len(self.backgrounds)]
        bg3 = self.backgrounds[(self.index - 1) % len(self.backgrounds)]  # Background on the left

        

        # Position the second and third backgrounds correctly
        bg2.rect.x = bg1.rect.right  # Place next background to the right
        bg3.rect.x = bg1.rect.left - bg3.rect.width  # Place previous background to the left

        # Apply camera transformation
        bg_rect1 = camera.apply(bg1.rect)
        bg_rect2 = camera.apply(bg2.rect)
        bg_rect3 = camera.apply(bg3.rect)

       
        # Draw the backgrounds
        window.blit(bg1.background, (bg_rect1.x, bg_rect1.y))
        window.blit(bg2.background, (bg_rect2.x, bg_rect2.y))
        window.blit(bg3.background, (bg_rect3.x, bg_rect3.y))

        

        # Background recycling: If bg1 moves offscreen, switch to the next or previous background
        if bg_rect1.left <= 0:  # Moving right, shift backgrounds
            self.index = (self.index + 1) % len(self.backgrounds)
            
        elif bg_rect1.right >= window.get_width():  # Moving left, shift backgrounds
            self.index = (self.index - 1) % len(self.backgrounds)
     

class Background:
    def __init__(self, path, window):
        self.path = path
        self.background = pygame.image.load(self.path).convert()
        self.background = pygame.transform.scale(self.background, (window.get_width(), window.get_height()))

        # Create a rect that represents the background's position
        self.rect = pygame.Rect(0, 0, window.get_width(), window.get_height())

    def update(self, camera):
        """Update background position (if needed)."""
        pass  # Background position is controlled by `BackgroundManager`


    # Example usage: Add 10 platforms
platforms = [
    {"x": i * 50, "y": 750, "width": 50, "height": 50, "type": None}
        for i in range(80)
    ]

add_objects("levels.json", "1", "platforms", platforms)

