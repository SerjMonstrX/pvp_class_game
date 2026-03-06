import pygame
import sys
from random import randint

from classes.Characters import Warrior  # для теста пока только воин
from classes.Player import Player

pygame.init()
damage_font = pygame.font.SysFont("arial", 40, bold=True)
screen = pygame.display.set_mode((1920, 1080))
pygame.display.set_caption("PVP Battle Game")

# Загрузка ресурсов
background = pygame.image.load("assets/backgrounds/battlefield_1.png").convert()
warrior_img = pygame.image.load("assets/characters/warrior.png").convert_alpha()
unit_size = (350, 250)
warrior_img = pygame.transform.smoothscale(warrior_img, unit_size)
warrior_mask = pygame.mask.from_surface(warrior_img)
warrior_outline = warrior_mask.outline()

# Создаём игроков
p_1 = Player("Zero")
p_2 = Player("Drago")

# Добавляем персонажей с привязкой модели
for _ in range(3):
    w = Warrior(player=p_1)
    w.img = warrior_img
    w.mask = warrior_mask
    w.outline = warrior_outline
    p_1.characters.append(w)

for _ in range(3):
    w = Warrior(player=p_2)
    w.img = warrior_img
    w.mask = warrior_mask
    w.outline = warrior_outline
    p_2.characters.append(w)

# Позиции
left_positions = [(50, 220), (50, 420), (50, 620)]
right_positions = [(1000, 220), (1000, 420), (1000, 620)]

for char, pos in zip(p_1.characters, left_positions):
    char.pos = pos

for char, pos in zip(p_2.characters, right_positions):
    char.pos = pos

selected_unit = None
target_unit = None

shake_target = None
shake_timer = 0

damage_texts = []
knockback_target = None
knockback_timer = 0
knockback_power = 0

clock = pygame.time.Clock()
running = True
shake_offset = (0, 0)
while running:
    mouse_pos = pygame.mouse.get_pos()
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            clicked_own_unit = False
            # Выбор своего юнита
            for char in p_1.characters:
                rel_x = mouse_pos[0] - char.pos[0]
                rel_y = mouse_pos[1] - char.pos[1]
                if 0 <= rel_x < unit_size[0] and 0 <= rel_y < unit_size[1]:
                    if char.mask.get_at((rel_x, rel_y)):
                        selected_unit = char
                        clicked_own_unit = True
                        target_unit = None
                        print(f"Выбран {char.__class__.__name__} игрока")
                        break
            # Выбор врага, если выбран свой юнит
            if selected_unit and not clicked_own_unit:
                for char in p_2.characters:
                    rel_x = mouse_pos[0] - char.pos[0]
                    rel_y = mouse_pos[1] - char.pos[1]
                    if 0 <= rel_x < unit_size[0] and 0 <= rel_y < unit_size[1]:
                        if char.mask.get_at((rel_x, rel_y)):
                            target_unit = char
                            print(f"{selected_unit.__class__.__name__} атакует {char.__class__.__name__}")
                            # Применяем урон
                            damage = max(selected_unit.attack_power - char.defence, 0)
                            char.hp -= damage
                            print(f"Урон: {damage}, HP врага: {char.hp}")

                            # тряска
                            shake_target = char
                            shake_timer = 15

                            # отбрасывание
                            knockback_target = char
                            knockback_timer = 10
                            knockback_power = 40

                            # текст урона
                            damage_texts.append({
                                "text": f"-{damage}",
                                "x": char.pos[0] + unit_size[0] // 2,
                                "y": char.pos[1],
                                "timer": 60
                            })

                            shake_target = char
                            shake_timer = 15

                            # Удаляем убитого
                            if char.hp <= 0:
                                p_2.characters.remove(char)
                                print(f"{char.__class__.__name__} погиб")
                            # Снимаем выделение
                            selected_unit = None
                            target_unit = None
                            break

    screen.blit(background, (0, 0))

    # Рисуем левую команду
    for char in p_1.characters:
        screen.blit(char.img, char.pos)
        # HP-бар
        bar_width = 150
        bar_height = 10
        hp_ratio = char.hp / char.max_hp
        bar_x = char.pos[0] + (unit_size[0] - bar_width) // 2
        bar_y = char.pos[1] - 15
        hp_bar_bg = pygame.Rect(bar_x, bar_y, bar_width, bar_height)
        hp_bar = pygame.Rect(bar_x, bar_y, bar_width * hp_ratio, bar_height)
        pygame.draw.rect(screen, (100, 100, 100), hp_bar_bg)
        pygame.draw.rect(screen, (0, 255, 0), hp_bar)
        pygame.draw.rect(screen, (0, 0, 0), hp_bar_bg, 2)

        # Подсветка при наведении
        rel_x = mouse_pos[0] - char.pos[0]
        rel_y = mouse_pos[1] - char.pos[1]
        if 0 <= rel_x < unit_size[0] and 0 <= rel_y < unit_size[1]:
            if char.mask.get_at((rel_x, rel_y)) and char != selected_unit:
                outline_shifted = [(x + char.pos[0], y + char.pos[1]) for x, y in char.outline]
                pygame.draw.polygon(screen, (255, 255, 0), outline_shifted, 3)

        # Подсветка выбранного
        if char == selected_unit:
            outline_shifted = [(x + char.pos[0], y + char.pos[1]) for x, y in char.outline]
            pygame.draw.polygon(screen, (0, 255, 0), outline_shifted, 3)

    # Рисуем правую команду
    for char in p_2.characters:

        draw_x, draw_y = char.pos
        if char == shake_target and shake_timer > 0:
            draw_x += randint(-8, 8)
            draw_y += randint(-5, 5)

        # отбрасывание
        if char == knockback_target and knockback_timer > 0:
            draw_x += knockback_power

        if char == shake_target and shake_timer > 0:
            offset_x = randint(-8, 8)
            offset_y = randint(-5, 5)
            draw_pos = (char.pos[0] + offset_x, char.pos[1] + offset_y)

        screen.blit(char.img, (draw_x, draw_y))

        # HP-бар
        bar_width = 150
        bar_height = 10
        hp_ratio = char.hp / char.max_hp
        bar_x = char.pos[0] + (unit_size[0] - bar_width) // 2
        bar_y = char.pos[1] - 15
        hp_bar_bg = pygame.Rect(bar_x, bar_y, bar_width, bar_height)
        hp_bar = pygame.Rect(bar_x, bar_y, bar_width * hp_ratio, bar_height)
        pygame.draw.rect(screen, (100, 100, 100), hp_bar_bg)
        pygame.draw.rect(screen, (0, 255, 0), hp_bar)
        pygame.draw.rect(screen, (0, 0, 0), hp_bar_bg, 2)

        # Подсветка врагов при наведении и выбранном юните
        if selected_unit:
            rel_x = mouse_pos[0] - char.pos[0]
            rel_y = mouse_pos[1] - char.pos[1]
            if 0 <= rel_x < unit_size[0] and 0 <= rel_y < unit_size[1]:
                if char.mask.get_at((rel_x, rel_y)):
                    outline_shifted = [(x + char.pos[0], y + char.pos[1]) for x, y in char.outline]
                    pygame.draw.polygon(screen, (255, 0, 0), outline_shifted, 3)

                    # Стрелка от выбранного к врагу
                    start_pos = (selected_unit.pos[0] + unit_size[0] // 2,
                                 selected_unit.pos[1] + unit_size[1] // 2)
                    end_pos = (char.pos[0] + unit_size[0] // 2,
                               char.pos[1] + unit_size[1] // 2)
                    pygame.draw.line(screen, (255, 0, 0), start_pos, end_pos, 5)

                    # Кончик стрелки
                    arrow_size = 20
                    direction = pygame.math.Vector2(end_pos[0] - start_pos[0], end_pos[1] - start_pos[1])
                    if direction.length() != 0:
                        direction = direction.normalize()
                        perp = pygame.math.Vector2(-direction.y, direction.x)
                        point1 = (end_pos[0], end_pos[1])
                        point2 = (end_pos[0] - direction.x * arrow_size + perp.x * arrow_size / 2,
                                  end_pos[1] - direction.y * arrow_size + perp.y * arrow_size / 2)
                        point3 = (end_pos[0] - direction.x * arrow_size - perp.x * arrow_size / 2,
                                  end_pos[1] - direction.y * arrow_size - perp.y * arrow_size / 2)
                        pygame.draw.polygon(screen, (255, 0, 0), [point1, point2, point3])
    if shake_timer > 0:
        shake_timer -= 1
    if knockback_timer > 0:
        knockback_timer -= 1
        knockback_power *= 0.6
    for dmg in damage_texts[:]:
        text_surface = damage_font.render(dmg["text"], True, (255, 50, 50))
        screen.blit(text_surface, (dmg["x"], dmg["y"]))

        dmg["y"] -= 1
        dmg["timer"] -= 1

        if dmg["timer"] <= 0:
            damage_texts.remove(dmg)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()