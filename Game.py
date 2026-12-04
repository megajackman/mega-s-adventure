#hey heads us to anyone looking the player spawns at 300 x 300y and y is inverted for anyone modeing or helping me out as a fyi -mega :)
import pygame
import os
import time
import sqlite3
#important stuff idk but you must do it
conn = sqlite3.connect("thebestdatabaseever.db")
cursor = conn.cursor()

# Create save_data table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS save_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    x_pos INTEGER,
    y_pos INTEGER,
    scrap INTEGER,
    unlock_knife BOOLEAN
)
""")
conn.commit()


attack_ID = 0  
menu_on = False
menu_id = 1
talking_ID = 0
stun = False
unlock_knife = False
scrap = 0
attacking = False

pygame.init()
pygame.font.init()
font = pygame.font.SysFont('Arial', 30)
debug = True
mouse_debug = False
# Frame rate setup
fps = 60

lastmove = 1
# Music setup
no_music = True
pygame.mixer.music.load("megaworld.mp3")
if not no_music:
    pygame.mixer.music.play(-1)

# I-frame setup
lasttimehit = 0
iframes = 2

#npc setup
class npc(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("npc.png")
        self.image = pygame.transform.scale(self.image, (100, 100))
        self.rect = self.image.get_rect(topleft=(x, y))
npc_spawns = [(500, 500)]



# Game window
sh = 800
sw = 600
screen = pygame.display.set_mode((sh, sw))
pygame.display.set_caption("Mega's Adventure")

# Icon
icon = pygame.image.load("icon.png")
icon = pygame.transform.scale(icon, (64, 64))
pygame.display.set_icon(icon)

# Health
health = 4
max_health = 4
megaicon = pygame.image.load("playericon.png")
megaicon = pygame.transform.scale(megaicon, (100, 100))

# Camera setup
camera_x = 0
camera_y = 0

player_icon_background = pygame.Rect(0, 0, 100, 100)

# Boss 1
class boss1(pygame.sprite.Sprite):
    def __init__(self, x, y):
        self.image = pygame.image.load("bossbase.png")
        self.image = pygame.transform.scale(self.image, (100, 100))

class heal(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("Cheesee_puff.png")
        self.image = pygame.transform.scale(self.image, (100, 100))
        self.rect = self.image.get_rect(topleft=(x, y))

heal_spawns = [(1350, 1350), (1250, 1350), (1150, 1350)]
heals = []
for heal_x, heal_y in heal_spawns:
    b = heal(heal_x, heal_y)
    heals.append(b)


# BadGuy Sprite
class badguy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("badguy.png")
        self.image = pygame.transform.scale(self.image, (100, 100))
        self.rect = self.image.get_rect(topleft=(x, y))

# backgrounds
background = pygame.image.load("0x 0y.png")
background = pygame.transform.scale(background, (2000, 2000))
newland = pygame.image.load("1x 0y.png")
newland = pygame.transform.scale(newland, (2000, 2000))
newnewland = pygame.image.load("-1x 0y.png")
newnewland = pygame.transform.scale(newnewland, (2000, 2000))
upland = pygame.image.load("-1x 0y.png")
upland = pygame.transform.scale(upland, (2000, 2000))
newupland = pygame.image.load("-1x 0y.png")
newupland = pygame.transform.scale(newupland, (2000, 2000))
newnewupland = pygame.image.load("-1x 0y.png")
newnewupland = pygame.transform.scale(newnewupland, (2000, 2000))
downland = pygame.image.load("-1x 0y.png")
downland = pygame.transform.scale(downland, (2000, 2000))
newdownland = pygame.image.load("-1x 0y.png")
newdownland = pygame.transform.scale(newdownland, (2000, 2000))
newnewdownland = pygame.image.load("-1x 0y.png")
newnewdownland = pygame.transform.scale(newnewdownland, (2000, 2000))
newnewnewupland = pygame.image.load("-1x 1y.png")
newnewnewupland = pygame.transform.scale(newnewnewupland, (2000, 2000))
superupland = pygame.image.load("-1x 1y.png")
superupland = pygame.transform.scale(superupland, (2000, 2000))
newsuperupland = pygame.image.load("-1x 1y.png")
newsuperupland = pygame.transform.scale(newsuperupland, (2000, 2000))

# Spawns
badguy_spawns = [(400, 400), (800, 500),
                 (-500, 400), (0, 600),
                 (-300, 600), (20, -600),
                 (-150, -1800), (50, -1800), (60, -2200),
                 (-170, -2200)]
tree_spawns = [
    (1200, 300), 
    (-250, -2000), (-250, -2100), (-350, -2100), (-450, -2100), (-550, -2100), (-650, -2100), (100, -2100), (150, -100), (200, -2100), (300, -2100), (400, -2100), (500, -2100), (600, -2100), (700, -2100), (-350, -2000), (-450, -2000), (-550, -2000), (-650, -2000), (-750, -2100), (-850, -2100), (-950, -2100), (-1050, -2100),
    (-750, -2000), (-850, -2000), (-950, -2000), (-1050, -2000), (-1150, -2000), (-1250, -2000), (-1350, -2000), (-1450, -2000), (-1500, -2000),
    (2500, -2000), (2500, -1900), (2500, -1800), (2500, -1700), (2500, -1600), (2500, -1500), (2500, -1400), (2500, -1300), (2500, -1200), (2500, -1100),
    (2500, -1000), (2500, -900), (2500, -800), (2500, -700), (2500, -600), (2500, -500), (2500, -400), (2500, -300), (2500, -200), (2500, -100), (2500, 0), (2500, 100),
    (2500, 200), (2500, 300), (2500, 400), (2500, 500), (2500, 600), (2500, 700), (2500, 800), (2500, 900), (2500, 1000), (2500, 1100),
    (2500, 1200), (2500, 1300), (2500, 1400), (2500, 1500), (2500, 1600), (2500, 1700), (2500, 1800), (2500, 1900), (2500, 2000), (100, -2000), (200, -2000),
    (300, -2000), (400, -2000), (500, -2000), (600, -2000), (700, -2000), (800, -2000), (900, -2000), (1000, -2000), (1100, -2000), (1200, -2000), (1300, -2000), (1400, -2000),
    (1500, -2000), (1600, -2000), (1700, -2000), (1800, -2000), (1900, -2000), (2000, -2000), (2100, -2000), (2200, -2000), (2300, -2000), (2400, -2000), (2500, -2000), (2600, -2000),
    (2500, -2000), (2600, -2000), (2700, -2000)
]

# Tree setup
tree_image = pygame.image.load("tree.png")
tree_image = pygame.transform.scale(tree_image, (100, 100))
tree_rects = [pygame.Rect(x, y, 100, 100) for x, y in tree_spawns]


#house set up
class house(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load("house.png")
        self.image = pygame.transform.scale(self.image, (300, 300))
        self.rect = self.image.get_rect(topleft=(x, y))

house_spawns = [(780, 110)]

houses = [] 
for house_x, house_y in house_spawns:
    h = house(house_x, house_y)
    houses.append(h)



# BadGuy setup
badguys = pygame.sprite.Group()
badguy_list = []
for x, y in badguy_spawns:
    bg = badguy(x, y)
    badguys.add(bg)
    badguy_list.append(bg)

# Turret setup
class turret(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((60, 60), pygame.SRCALPHA)
        pygame.draw.rect(self.image, (220, 220, 0), (10, 10, 40, 40))
        pygame.draw.rect(self.image, (255, 255, 0), (8, 8, 44, 44), 3)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.range_rect = pygame.Rect(x - 150, y - 150, 300, 300)
        self.fire_interval = random.randint(3000, 6000)
        self.next_fire_time = pygame.time.get_ticks() + self.fire_interval

    def try_fire(self, player_rect, now):
        if self.range_rect.colliderect(player_rect) and now >= self.next_fire_time:
            bullets.append(bullet(self.rect.centerx, self.rect.centery, player_rect.center))
            self.next_fire_time = now + random.randint(3000, 6000)

class bullet(pygame.sprite.Sprite):
    def __init__(self, x, y, target_center):
        super().__init__()
        self.image = pygame.Surface((12, 12), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 255, 0), (6, 6), 6)
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 8
        dx = target_center[0] - x
        dy = target_center[1] - y
        distance = max(1, (dx ** 2 + dy ** 2) ** 0.5)
        self.vx = (dx / distance) * self.speed
        self.vy = (dy / distance) * self.speed

    def update(self):
        self.rect.x += self.vx
        self.rect.y += self.vy


turret_spawns = [(900, 300), (1400, 1200)]
turret_list = []
for x, y in turret_spawns:
    turret_sprite = turret(x, y)
    turret_list.append(turret_sprite)

bullets = []

# npc setup
npc_group = pygame.sprite.Group()
npc_list = []
for x, y in npc_spawns:
    np = npc(x, y)
    npc_group.add(np)
    npc_list.append(np)

menu2 = pygame.image.load("menu.png")
menu2 = pygame.transform.scale(menu2, (100, 100))
menu2_rect = menu2.get_rect(topleft=(700, -17))

menu_real = pygame.Rect(0, 0, 600, 400)

# Player setup
player_idle = pygame.image.load("player.png")
player_idle = pygame.transform.scale(player_idle, (100, 100))

class player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = player_idle
        self.rect = self.image.get_rect(topleft=(x, y))
        self.speed = 10
        self.playermoveing = False
        self.walk_index = 0
        self.walk_cooldown = 100
        self.last_walk_update = pygame.time.get_ticks()
        self.facing_left = False

        # walking frames how works by cycling through the list of frames based on a cooldown timer
        self.walk_frames = [
            pygame.transform.scale(pygame.image.load("playerwalk1.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerwalk2.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerwalk3.png"), (100, 100))
        ]
        self.right_walk_frames = [
            pygame.transform.scale(pygame.image.load("playerwalk4.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerwalk5.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerwalk6.png"), (100, 100))
        ]
        self.walkup_frames = [
            pygame.transform.scale(pygame.image.load("playerwalkup1.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerwalkup2.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerwalkup3.png"), (100, 100))
        ]
        self.walkdown_frames = [
            pygame.transform.scale(pygame.image.load("playerwalkdown1.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("player2.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerwalkdown2.png"), (100, 100))
        ]

        # attack sprites - canonical right-facing frames
        self.attack_left_frames = [
            pygame.transform.scale(pygame.image.load("playerattackL1.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerattackL2.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerattackL3.png"), (100, 100)),
        ]
        #these are fliped
        self.attack_right = [
            pygame.transform.scale(pygame.image.load("playerattackR1.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerattackR2.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerattackR3.png"), (100, 100))
        ]

        # create left-facing frames by flipping the right-facing frames
        self.attack_left = [pygame.transform.flip(img, True, False) for img in self.attack_left_frames]

        # up/down attack frames (keep as lists even if single frame)
        self.attack_down = [
            pygame.transform.scale(pygame.image.load("playerattackdown1.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerattackdown2.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerattackdown3.png"), (100, 100))
        ]
        self.attack_up = [
            pygame.transform.scale(pygame.image.load("playerattackup.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerattackup2.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerattackup3.png"), (100, 100))
        ]
        self.sword_up = [
            pygame.transform.scale(pygame.image.load("playersword1.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playersword2.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playersword3.png"), (100, 100))
        ]
        self.knife_right = [
            pygame.transform.scale(pygame.image.load("playerknife1.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerknife2.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerknife3.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerknife4.png"), (100, 100))
        ]
        self.knife_left_frames = [
            pygame.transform.scale(pygame.image.load("playerknife5.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerknife6.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerknife7.png"), (100, 100)),
            pygame.transform.scale(pygame.image.load("playerknife8.png"), (100, 100))
        ]
        self.knife_left = [pygame.transform.flip(img, True, False) for img in self.knife_left_frames]

        # current/render image
        self.current_image = self.image

        # attack state
        self.attacking = False
        self.attack_start = 0
        self.attack_duration = 300  # ms, tweak to taste
        self.attack_dir = 1  # 1=down,2=up,3=left,4=right

        # animation state for attacks
        self.attack_index = 0
        self.attack_frame_time = 0
        self.current_attack_frames = []

    def moveup(self, now):
        self.rect.y -= self.speed
        self.playermoveing = True
        if now - self.last_walk_update > self.walk_cooldown:
            self.walk_index = (self.walk_index + 1) % len(self.walkup_frames)
            self.last_walk_update = now
        self.current_image = self.walkup_frames[self.walk_index]

    def movedown(self, now):
        self.rect.y += self.speed
        self.playermoveing = True
        if now - self.last_walk_update > self.walk_cooldown:
            self.walk_index = (self.walk_index + 1) % len(self.walkdown_frames)
            self.last_walk_update = now
        self.current_image = self.walkdown_frames[self.walk_index]

    def moveright(self, now):
        self.rect.x += self.speed
        self.facing_left = False
        self.playermoveing = True
        if now - self.last_walk_update > self.walk_cooldown:
            self.walk_index = (self.walk_index + 1) % len(self.walk_frames)
            self.last_walk_update = now
        self.current_image = self.walk_frames[self.walk_index]

    def moveleft(self, now):
        self.rect.x -= self.speed
        self.facing_left = True
        self.playermoveing = True
        if now - self.last_walk_update > self.walk_cooldown:
            self.walk_index = (self.walk_index + 1) % len(self.right_walk_frames)
            self.last_walk_update = now
        self.current_image = pygame.transform.flip(self.walk_frames[self.walk_index], True, False)


    def start_attack(self, direction, now):
        # direction: 1 down, 2 up, 3 left, 4 right
        self.attacking = True
        self.attack_start = now
        self.attack_dir = direction
        self.attack_index = 0
        self.attack_frame_time = now

        # pick the current attack frame list and set the first surface (not a list)
        if direction == 2:  # up
            self.current_attack_frames = self.attack_up
        elif direction == 1:  # down
            self.current_attack_frames = self.attack_down
        elif direction == 3:  # left
            # choose left-facing attack based on selected attack_ID
            if attack_ID == 0:
                self.current_attack_frames = self.attack_left
            elif attack_ID == 1:
                self.current_attack_frames = self.knife_left
        else:  # right (4)
            # choose right-facing attack based on selected attack_ID
            if attack_ID == 0:
                self.current_attack_frames = self.attack_right
            elif attack_ID == 1:
                self.current_attack_frames = self.knife_right

        # ensure we set a Surface (first frame) for rendering immediately
        if self.current_attack_frames:
            self.current_image = self.current_attack_frames[0]
        else:
            self.current_image = self.image

    def die(self):
        self.rect.x = 350
        self.rect.y = 350

    def update_attack(self, now):
        if not self.attacking:
            return
        # advance attack animation every 100 ms
        if now - self.attack_frame_time > 100:
            self.attack_index += 1
            self.attack_frame_time = now
            if self.current_attack_frames and self.attack_index < len(self.current_attack_frames):
                self.current_image = self.current_attack_frames[self.attack_index]

        # end attack after duration
        if now - self.attack_start > self.attack_duration:
            self.attacking = False
            self.current_attack_frames = []
            self.current_image = self.image
    

# Load saved position from database
# Check if P key is held to reset spawn to 300, 300
keys_at_start = pygame.key.get_pressed()
if keys_at_start[pygame.K_p]:
    spawn_x, spawn_y = 300, 300
else:
    cursor.execute("SELECT x_pos, y_pos, scrap, unlock_knife FROM save_data LIMIT 1")
    result = cursor.fetchone()
    if result:
        spawn_x, spawn_y, scrap_val, unlock_val = result
        spawn_x = int(spawn_x) if spawn_x is not None else 300
        spawn_y = int(spawn_y) if spawn_y is not None else 300
        scrap = int(scrap_val) if scrap_val is not None else 0
        unlock_knife = bool(int(unlock_val)) if unlock_val is not None else False
    else:
        spawn_x, spawn_y = 300, 300

player_sprite = player(spawn_x, spawn_y)
player = pygame.sprite.Group(player_sprite)

# hitbox setup
block_visible = False
block_timer = 0

block_surface = pygame.Surface((50, 50), pygame.SRCALPHA)  # allows alpha channel
block_surface.fill((255, 0, 0, 0))  # RGB + alpha (0 = fully transparent)
block_rect = block_surface.get_rect(topleft=(0, 0))

# talk hitbox setup 
block2_rect = pygame.Rect(0, 0, 100, 100)
block2_surface = pygame.Surface((100, 100), pygame.SRCALPHA)  
block2_surface.fill((0, 0, 0, 0)) 

mouse_hitbox_timer = 0
mouse_hitbox_visible = False
mouse_hitbox_surface = pygame.Surface((100, 100), pygame.SRCALPHA)
mouse_hitbox_surface.fill((255, 0, 0, 0))
mouse_hitbox_rect = mouse_hitbox_surface.get_rect(topleft=(0, 0))

title_screen = pygame.image.load("title screen.png")
title_screen = pygame.transform.scale(title_screen, (800, 600))

button_1 = pygame.Rect(0, 0, 50, 50)
button_2 = pygame.Rect(0, 0, 50, 50)
button_3 = pygame.Rect(0, 0, 200, 50)
button_4 = pygame.Rect(0, 0, 50, 50)

clock = pygame.time.Clock()
menu = True

while menu:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        if event.type == pygame.MOUSEMOTION:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if mouse_debug:
             print(f"x:{mouse_x} y:{mouse_y}")

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            menu = False

    screen.blit(title_screen, (0, 0))
    pygame.display.update()
    clock.tick(60)


# menu_open tracks whether the in-game menu is visible
menu_open = False
run = True
# ensure mouse_x/mouse_y exist
mouse_x, mouse_y = pygame.mouse.get_pos()
while run:
    now = pygame.time.get_ticks()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.MOUSEMOTION:
            mouse_x, mouse_y = pygame.mouse.get_pos()
            if mouse_debug:
                print(f"x:{mouse_x} y:{mouse_y}")

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mouse_hitbox_rect.topleft = (mouse_x, mouse_y)
            mouse_hitbox_visible = True
            mouse_hitbox_timer = time.time()
            if menu2_rect.collidepoint(mouse_x, mouse_y):
                menu_open = not menu_open
                if menu_open:
                    menu_id = 1
            # when menu is open the buttons are drawn with an offset; use the
            # same moved rects for collision checks so clicks register correctly
            if menu_open:
                b1_rect = button_1.move(125, 125)
                b2_rect = button_2.move(200, 125)
                b3_rect = button_3.move(125, 425)
                b4_rect = button_4.move(110, 110)
                if b1_rect.collidepoint(mouse_x, mouse_y):
                    menu_id = 2
                if b2_rect.collidepoint(mouse_x, mouse_y):
                    menu_id = 3
                if b3_rect.collidepoint(mouse_x, mouse_y):
                 if menu_id == 2:
                     attack_ID = 0
                elif menu_id == 3:
                    if unlock_knife == True:
                        attack_ID =2
                    elif scrap == 250 or scrap > 250:
                        unlcok_knife = True
                if b4_rect.collidepoint(mouse_x, mouse_y):
                   menu_id = 1


        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                # place block hitbox relative to player + direction
                block_rect.topleft = player_sprite.rect.topleft
                block_visible = True
                block_timer = time.time()
                if lastmove == 3:
                    block_rect.x = player_sprite.rect.x - 50
                elif lastmove == 4:
                    block_rect.x = player_sprite.rect.x + 100
                elif lastmove == 2:
                    block_rect.y = player_sprite.rect.y - 50
                elif lastmove == 1:
                    block_rect.y = player_sprite.rect.y + 100

                # trigger player's attack animation
                player_sprite.start_attack(lastmove, now)


    keys = pygame.key.get_pressed()
    # track previous position so we can resolve collisions axis-by-axis
    prev_x, prev_y = player_sprite.rect.x, player_sprite.rect.y
    moving = False

    # apply sprint speed before movement so it takes effect immediately
    if keys[pygame.K_LSHIFT]:
        player_sprite.speed = 5 if stun else 20
    else:
        player_sprite.speed = 5 if stun else 10

    # apply movement (may change both x and y)
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        player_sprite.moveup(now)
        moving = True
        lastmove = 2
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        player_sprite.movedown(now)
        moving = True
        lastmove = 1
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        player_sprite.moveleft(now)
        moving = True
        lastmove = 3
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        player_sprite.moveright(now)
        moving = True
        lastmove = 4

    # compute movement delta for axis resolution
    dx = player_sprite.rect.x - prev_x
    dy = player_sprite.rect.y - prev_y

    def collides_with_obstacles(rect):
        for tree_rect in tree_rects:
            if tree_rect.colliderect(rect):
                return True
        for h in houses:
            if h.rect.colliderect(rect):
                return True
        return False

    if dx != 0:
        player_sprite.rect.x = prev_x + dx
        if collides_with_obstacles(player_sprite.rect):
            player_sprite.rect.x = prev_x

    if dy != 0:
        player_sprite.rect.y = prev_y + dy
        if collides_with_obstacles(player_sprite.rect):
            player_sprite.rect.y = prev_y

    # Set to idle if not moving and not attacking
    if not moving and not player_sprite.attacking:
        player_sprite.current_image = player_sprite.image

    # update attack state (stop animation after duration)
    player_sprite.update_attack(now)

    if block_visible and time.time() - block_timer > 1:
        block_visible = False

    for bad in badguy_list:
        if player_sprite.rect.colliderect(bad.rect):
            if time.time() - lasttimehit > iframes:
                health = max(0, health - 1)
                lasttimehit = time.time()
        if block_rect.colliderect(bad.rect) and bad.rect.x == 400 and bad.rect.y == 400:
            badguys.remove(bad)
            badguy_list.remove(bad)
            scrap += 50
            break
        if block_rect.colliderect(bad.rect) and bad.rect.x == 800 and bad.rect.y == 500:
            badguys.remove(bad)
            badguy_list.remove(bad)
            scrap += 50
            break
        if block_rect.colliderect(bad.rect) and bad.rect.x == -500 and bad.rect.y == 400:
            badguys.remove(bad)
            badguy_list.remove(bad)
            scrap += 50
            break
        if block_rect.colliderect(bad.rect) and bad.rect.x == 0 and bad.rect.y == 600:
            badguys.remove(bad)
            badguy_list.remove(bad)
            scrap += 50
            break
        if block_rect.colliderect(bad.rect) and bad.rect.x == -300 and bad.rect.y == 600:
            badguys.remove(bad)
            badguy_list.remove(bad)
            scrap += 50
            break
        if block_rect.colliderect(bad.rect) and bad.rect.x == 20 and bad.rect.y == -600:
            badguys.remove(bad)
            badguy_list.remove(bad)
            scrap += 50
            break
        if block_rect.colliderect(bad.rect) and bad.rect.x == -150 and bad.rect.y == -1800:
            badguys.remove(bad)
            badguy_list.remove(bad)
            scrap += 50
            break
        if block_rect.colliderect(bad.rect) and bad.rect.x == 50 and bad.rect.y == -1800:
            badguys.remove(bad)
            badguy_list.remove(bad)
            scrap += 50
            break
        if block_rect.colliderect(bad.rect) and bad.rect.x == 60 and bad.rect.y == -2200:
            badguys.remove(bad)
            badguy_list.remove(bad)
            scrap += 50
            break
        if block_rect.colliderect(bad.rect) and bad.rect.x == -170 and bad.rect.y == -2200:
            badguys.remove(bad)
            badguy_list.remove(bad)
            scrap += 50
            break

    for h in heals[:]:
        if player_sprite.rect.colliderect(h.rect) and h.rect.x == 1350 and h.rect.y == 1350:
            health = 4
            heals.remove(h)
        if player_sprite.rect.colliderect(h.rect) and h.rect.x == 1250 and h.rect.y ==  1350:
            health = 4
            heals.remove(h)
        if player_sprite.rect.colliderect(h.rect) and h.rect.x == 1150 and h.rect.y ==  1350:
            health = 4
            heals.remove(h)
        


   
    for tree_rect in tree_rects:
        if tree_rect.colliderect(player_sprite.rect):
            player_sprite.rect.x = prev_x
            if not tree_rect.colliderect(player_sprite.rect):
                prev_x = player_sprite.rect.x
                continue

            player_sprite.rect.x = prev_x + dx
            player_sprite.rect.y = prev_y
            if not tree_rect.colliderect(player_sprite.rect):

                prev_y = player_sprite.rect.y
                continue

            player_sprite.rect.x = prev_x
            player_sprite.rect.y = prev_y
            break
    

    for h in houses:
        if h.rect.colliderect(player_sprite.rect):
            # try revert X only
            player_sprite.rect.x = prev_x
            if not h.rect.colliderect(player_sprite.rect):
                # X revert fixed collision; keep Y movement
                prev_x = player_sprite.rect.x
                continue

            # X-only didn't fix: restore X movement and try revert Y only
            player_sprite.rect.x = prev_x + dx
            player_sprite.rect.y = prev_y
            if not h.rect.colliderect(player_sprite.rect):
                # Y revert fixed collision; keep X movement
                prev_y = player_sprite.rect.y
                continue

            # neither axis alone fixed the overlap: revert both to previous pos
            player_sprite.rect.x = prev_x
            player_sprite.rect.y = prev_y
            break
    
    camera_x = player_sprite.rect.x - sh // 2
    camera_y = player_sprite.rect.y - sw // 2
    camera_x = max(-2000, min(camera_x, 3200))
    camera_y = max(-4000, min(camera_y, 1400))
    if player_sprite.rect.x > 3900:
        player_sprite.rect.x = 3900
    if player_sprite.rect.x < -2000:
        player_sprite.rect.x = -2000
    if player_sprite.rect.y < -4000:
        player_sprite.rect.y = -4000
    if player_sprite.rect.y > 1900:
        player_sprite.rect.y = 1900


    screen.blit(newland, (-2000 - camera_x, -camera_y))
    screen.blit(background, (-camera_x, -camera_y))
    screen.blit(newnewland, (2000 - camera_x, -camera_y))
    screen.blit(upland, (0 - camera_x, -2000 - camera_y))
    screen.blit(newupland, (-2000 - camera_x, -2000 - camera_y))
    screen.blit(newnewupland, (2000 - camera_x, -2000 - camera_y))
    screen.blit(downland, (-camera_x, 2000 - camera_y))
    screen.blit(newdownland, (-2000 - camera_x, 2000 - camera_y))
    screen.blit(newnewdownland, (2000 - camera_x, 2000 - camera_y))
    screen.blit(newnewnewupland, (0 - camera_x, -4000 - camera_y))
    screen.blit(superupland, (-2000 - camera_x, -4000 - camera_y))
    screen.blit(newsuperupland, (2000 - camera_x, -4000 - camera_y))
    


    for t in tree_rects:
        screen.blit(tree_image, t.move(-camera_x, -camera_y))
    for bad in badguy_list:
        screen.blit(bad.image, bad.rect.move(-camera_x, -camera_y))
    for npc in npc_list:
        screen.blit(npc.image, npc.rect.move(-camera_x, -camera_y))
    for h in houses:
         screen.blit(h.image, h.rect.move(-camera_x, -camera_y))
    for b in heals:
        screen.blit(b.image, b.rect.move(-camera_x, -camera_y))
    
            
    screen.blit(player_sprite.current_image, player_sprite.rect.move(-camera_x, -camera_y))
    
    if menu_on == True:
     pygame.draw.rect(screen, (100, 100, 100), menu_real.move(100, 100))

    # Health bar
    for i in range(max_health):
        bg_bar = pygame.Rect(110 + i * 50, 30, 40, 80)
        pygame.draw.rect(screen, (255, 0, 0), bg_bar)
    for i in range(health):
        fg_bar = pygame.Rect(110 + i * 50, 30, 40, 80)
        pygame.draw.rect(screen, (0, 0, 255), fg_bar)
    if health == 0:
        player_sprite.die()
        health = 4

    screen.blit(megaicon, (0, 0))
    screen.blit(menu2, (700, -17))
    text_surface = font.render(f"Scrap: {scrap}", True, (0, 0, 0))
    screen.blit(text_surface, (350, 20))
    if menu_open:
        draw_rect = menu_real.move(100, 100)
        pygame.draw.rect(screen, (50, 50, 50), draw_rect)
        pygame.draw.rect(screen, (200, 200, 200), draw_rect, 3)
    if menu_open and menu_id == 1:
        pygame.draw.rect(screen, (150, 150, 150), button_1.move(125, 125))
        pygame.draw.rect(screen, (150, 150, 150), button_2.move(200, 125))
    if menu_id == 2 and menu_open == True: 
        pygame.draw.rect(screen, (150, 150, 150), button_3.move(125, 425))
        pygame.draw.rect(screen, (150, 150, 150), button_4.move(110, 110))
    if debug:
     print(f"Mega's position → X: {player_sprite.rect.x}  Y: {player_sprite.rect.y}")

    block2_rect.y = player_sprite.rect.y

    pygame.display.update()

    clock.tick(fps)

try:
    cursor.execute("DELETE FROM save_data")
    cursor.execute(""" 
    INSERT INTO save_data (x_pos, y_pos, scrap, unlock_knife)
    VALUES (?, ?, ?, ?);
    """, (int(player_sprite.rect.x), int(player_sprite.rect.y), int(scrap), int(unlock_knife)))
    conn.commit()
    print("Player position saved!")
finally:
    conn.close()
pygame.quit()