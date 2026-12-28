# import
from dataclasses import dataclass

import pygame
import pygame_gui

# descriptor
class NonNegativeValue:
    def __set_name__(self, owner, name):
        self.name = f"_{name}"

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.name)

    def __set__(self, instance, value):
        if value < 0:
            raise ValueError(f"Value must be >= 0")
        setattr(instance, self.name, value)

# data structure
@dataclass
class Upgrade:
    name: str
    cost: float
    bonus: float
    upgrade_type: str
    type: str
    btn : pygame_gui.elements.UIButton | None = None

# Game
class Game:

    point = NonNegativeValue()
    point_per_time = NonNegativeValue()

    def __init__(self):
        self.running = True
        pygame.init()

        # display
        pygame.display.set_icon(pygame.image.load("kwiat.png"))
        pygame.display.set_caption("flower clicker")

        # prime Values
        self.point_per_click = 1.0
        self.a = 0
        self.rotation_speed = 20
        self.Upgrade = "UPGRADE"
        self.clock = pygame.time.Clock()
        self.dt = 0
        self.click_timer = 0.0
        self.click_duration = 0.1
        self.running = True
        self.point_per_time = 0

        # screen
        self.main_width = 1200
        self.main_height = 800
        self.screen = pygame.display.set_mode((self.main_width,self.main_height))
        self.manager = pygame_gui.UIManager((self.main_width, self.main_height))

        # flower blocks
        self.flower_width = self.main_width - 500  # 700 px
        self.flower_area = pygame.FRect(0, 0, self.flower_width, self.main_height)

        # flower
        self.flower = pygame.image.load("kwiat.png").convert_alpha()
        self.flower = pygame.transform.scale(self.flower, (400, 400))
        self.flower_position = self.flower.get_frect(center=self.flower_area.center)
        self.hitbox = self.flower_position

        # points
        self.point = 500.0
        self.point_font = pygame.font.SysFont("Arial", 20)
        self.points_background = pygame.FRect(10, 10, 200, 40)

        # upgrade blocks
        self.upgrade_width = self.main_width - self.flower_width  # 500 px
        self.upgrade_area = pygame_gui.elements.UIScrollingContainer(
            relative_rect=pygame.Rect(self.flower_width, 60, self.upgrade_width, self.main_height - 60),
            manager=self.manager,
            allow_scroll_x=False,
        )

        # option upgrade

        self.option_upgrade = [
            {"name": "better click", "cost": 10, "type": "click", "bonus": 0.10, "btn": None, },
            {"name": "bronze click", "cost": 120, "type": "click", "bonus": 1, "btn": None, },

            {"name": "lazy bee", "cost": 500, "type": "automatically", "bonus": 5, "btn": None, },

            {"name": "silver click", "cost": 600, "type": "click", "bonus": 10, "btn": None, },
            {"name": "iron click", "cost": 1000, "type": "click", "bonus": 20, "btn": None, },

            {"name": "normal bee", "cost": 1300, "type": "automatically", "bonus": 15, "btn": None, },

            {"name": "golden click", "cost": 1500, "type": "click", "bonus": 25, "btn": None, },
            {"name": "diamond click", "cost": 2000, "type": "click", "bonus": 30, "btn": None, },
            {"name": "VIP click", "cost": 2500, "type": "click", "bonus": 35, "btn": None, },

            {"name": "fast bee", "cost": 2800, "type": "automatically", "bonus": 50, "btn": None, },

            {"name": "premium click", "cost": 3500, "type": "click", "bonus": 60, "btn": None, },
            {"name": "premium vip click", "cost": 5000, "type": "click", "bonus": 70, "btn": None, },

            {"name": "hyper bee", "cost": 5500, "type": "automatically", "bonus": 100, "btn": None, },
        ]

        for i, upg in enumerate(self.option_upgrade):
            btn = pygame_gui.elements.UIButton(
                relative_rect=pygame.Rect((10, 10 + i * 65), (450, 55)),
                text=f"Name:{self.option_upgrade[i]['name']}  Type:{self.option_upgrade[i]['type']}  Cost:{self.option_upgrade[i]['cost']}",
                manager=self.manager,
                container=self.upgrade_area

            )
            upg["btn"] = btn

        self.upgrade_area.set_scrollable_area_dimensions((470, 10 + len(self.option_upgrade) * 65))


    def buy_upgrade(self, upg)->bool:
         if self.point >= upg.cost:
            self.point = round(self.point - upg.cost, 2)

            if upg.upgrade_type == "click":
                    self.point_per_click = round(self.point_per_click + upg.bonus, 2)
            elif upg.upgrade_type == "automatically":
                    self.point_per_time = round(self.point_per_time + upg.bonus, 2)

            upg.cost = round(upg.cost * 1.1, 2)
            upg.btn.set_text(f"Name:{upg.name}  Type:{upg.upgrade_type}  Cost:{upg.cost}")
            return True
         return False

    def start(self):
        while self.running:
            # delta time
            dt = self.clock.tick(60) / 1000
            self.a = (self.a + self.rotation_speed * dt) % 360
            self.point += self.point_per_time * dt

            # events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False

                # flower event
                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if self.hitbox.collidepoint(event.pos):
                        self.point = round(self.point + self.point_per_click, 2)
                        self.click_timer = self.click_duration

                #upgrade event
                if event.type == pygame_gui.UI_BUTTON_PRESSED:
                    for upg in self.option_upgrade:
                        if event.ui_element == upg["btn"]:
                            if self.point >= upg["cost"]:
                                self.point = round(self.point - upg["cost"], 2)

                                if upg["type"] == "click":
                                    self.point_per_click = round(self.point_per_click + upg["bonus"], 2)
                                if upg["type"] == "automatically":
                                    self.point_per_time = round(self.point_per_time + upg["bonus"], 2)

                                upg["cost"] = round(upg["cost"] * 1.1 , 2)
                                upg["btn"].set_text(f"Name:{upg['name']}  Type:{upg['type']}  Cost:{upg['cost']}")


                self.manager.process_events(event)

            if self.click_timer > 0:
                self.click_timer -= dt

            # txt
            point_area = self.point_font.render(f"{self.point:.2f}", True, (255, 255, 255))
            upgrade_text =self. point_font.render(self.Upgrade, True, (255, 255, 255))

            # rotate image
            current_scale = 0.9 if self.click_timer > 0 else 1.0
            rotate_flower = pygame.transform.rotozoom(self.flower, self.a, current_scale)
            rotated_rect = rotate_flower.get_frect(center=self.flower_area.center)

            # display
            self.screen.fill((30, 30, 45))
            pygame.draw.rect(self.screen, (40, 90, 40), self.flower_area)
            pygame.draw.rect(self.screen, (80, 120, 80), self.points_background)
            self.screen.blit(point_area, (self.points_background.x + 10, self.points_background.y + 8))
            self.screen.blit(rotate_flower, rotated_rect)
            self.screen.blit(upgrade_text, (self.flower_width + 15, 20))

            # pygame_ui
            self.manager.update(dt)
            self.manager.draw_ui(self.screen)

            pygame.display.flip()

        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.start()
