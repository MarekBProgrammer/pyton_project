# import
import pygame
import pygame_gui

pygame.init()
clock = pygame.time.Clock()

# display
pygame.display.set_icon(pygame.image.load("kwiat.png"))
pygame.display.set_caption("flower clicker")

# prime value
point_per_click = 1.0
a = 0
rotation_speed = 20
Upgrade = "UPGRADE"

# screen
main_width = 1200
main_height = 800
screen = pygame.display.set_mode((main_width, main_height))
manager = pygame_gui.UIManager((main_width, main_height))

# flower blocks
flower_width = main_width - 500       # 700 px
flower_area = pygame.FRect(0, 0, flower_width, main_height)

# flower
flower = pygame.image.load("kwiat.png").convert_alpha()
flower = pygame.transform.scale(flower, (400, 400))
flower_position = flower.get_frect(center=flower_area.center)
hitbox = flower_position

# upgrade blocks
upgrade_width = main_width - flower_width  # 500 px
upgrade_area = pygame_gui.elements.UIScrollingContainer(
    relative_rect=pygame.Rect(flower_width, 60, upgrade_width, main_height - 60),
    manager=manager,
    allow_scroll_x=False,
)

# option upgrade
option_upgrade = [
    {"name": "better click", "cost":10, "type": "click", "bonus":0.10, "btn": None,},
    {"name": "bronze click", "cost":120, "type": "click", "bonus":1, "btn": None,},

    {"name": "lazy bee", "cost":500, "type": "automatically", "bonus":5, "btn": None,},

    {"name": "silver click", "cost":600, "type": "click", "bonus":10, "btn": None,},
    {"name": "iron click", "cost":1000, "type": "click", "bonus":20, "btn": None,},

    {"name": "normal bee", "cost":1300, "type": "automatically", "bonus":15, "btn": None,},

    {"name": "golden click", "cost":1500, "type": "click", "bonus":25, "btn": None,},
    {"name": "diamond click", "cost":2000, "type": "click", "bonus":30, "btn": None,},
    {"name": "VIP click", "cost":2500, "type": "click", "bonus":35, "btn": None,},

    {"name":"fast bee", "cost":2800, "type": "automatically", "bonus":50, "btn": None,},

    {"name": "premium click", "cost":3500, "type": "click", "bonus":60, "btn": None,},
    {"name": "premium vip click", "cost":5000, "type": "click", "bonus":70, "btn": None,},

    {"name": "hyper bee", "cost":5500, "type": "automatically", "bonus":100, "btn": None,},
]
for i, upg in enumerate(option_upgrade):
    btn = pygame_gui.elements.UIButton(
        relative_rect=pygame.Rect((10, 10 + i * 65), (450, 55)),
        text=f"Name:{option_upgrade[i]['name']}  Type:{option_upgrade[i]['type']}  Cost:{option_upgrade[i]['cost']}",
        manager=manager,
        container=upgrade_area

    )
    upg["btn"] = btn

upgrade_area.set_scrollable_area_dimensions((470, 10 + len(option_upgrade) * 65))

# points
point = 500.0
point_font = pygame.font.SysFont("Arial", 20)
points_background = pygame.FRect(10, 10, 200, 40)

# primal value
dt = 0
click_timer = 0.0
click_duration = 0.1
running = True
point_per_time = 0

# Game
while running:
    # delta time
    dt = clock.tick(60) / 1000
    a = (a + rotation_speed * dt) % 360
    point += point_per_time * dt

    # events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # flower event
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if hitbox.collidepoint(event.pos):
                point = round(point + point_per_click, 2)
                click_timer = click_duration

        #upgrade event
        if event.type == pygame_gui.UI_BUTTON_PRESSED:
            for upg in option_upgrade:
                if event.ui_element == upg["btn"]:
                    if point >= upg["cost"]:
                        point = round(point - upg["cost"], 2)

                        if upg["type"] == "click":
                            point_per_click = round(point_per_click + upg["bonus"], 2)
                        if upg["type"] == "automatically":
                            point_per_time = round(point_per_time + upg["bonus"], 2)

                        upg["cost"] = round(upg["cost"] * 1.1 , 2)
                        upg["btn"].set_text(f"Name:{upg['name']}  Type:{upg['type']}  Cost:{upg['cost']}")


        manager.process_events(event)

    if click_timer > 0:
        click_timer -= dt

    # txt
    point_area = point_font.render(f"{point:.2f}", True, (255, 255, 255))
    upgrade_text = point_font.render(Upgrade, True, (255, 255, 255))

    # rotate image
    current_scale = 0.9 if click_timer > 0 else 1.0
    rotate_flower = pygame.transform.rotozoom(flower, a, current_scale)
    rotated_rect = rotate_flower.get_frect(center=flower_area.center)

    # display
    screen.fill((30, 30, 45))
    pygame.draw.rect(screen, (40, 90, 40), flower_area)
    pygame.draw.rect(screen, (80, 120, 80), points_background)
    screen.blit(point_area, (points_background.x + 10, points_background.y + 8))
    screen.blit(rotate_flower, rotated_rect)
    screen.blit(upgrade_text, (flower_width + 15, 20))

    # pygame_ui
    manager.update(dt)
    manager.draw_ui(screen)

    pygame.display.flip()

pygame.quit()
