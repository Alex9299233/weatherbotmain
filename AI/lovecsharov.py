import pygame
import random
import sys

# Инициализация Pygame
pygame.init()

# Константы
WIDTH, HEIGHT = 600, 400
FPS = 60
WHITE = (255, 255, 255)
GREEN = (76, 175, 80)

# Создание окна
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Ловец шаров")
clock = pygame.time.Clock()

# Игровые переменные
score = 0
missed = 0
game_running = False
balls = []

# Корзина игрока
basket = {
    "x": WIDTH // 2 - 50,
    "y": HEIGHT - 30,
    "width": 100,
    "height": 20,
    "speed": 8
}

# Шрифты
font = pygame.font.SysFont('Arial', 24)


def create_ball():
    """Создает новый шар"""
    radius = random.randint(10, 25)
    x = random.randint(radius, WIDTH - radius)
    y = -radius
    color = (
        random.randint(50, 255),
        random.randint(50, 255),
        random.randint(50, 255)
    )
    speed = random.uniform(2, 5)
    balls.append({"x": x, "y": y, "radius": radius, "color": color, "speed": speed})


def draw_basket():
    """Рисует корзину"""
    pygame.draw.rect(screen, GREEN, (basket["x"], basket["y"], basket["width"], basket["height"]))


def draw_balls():
    """Рисует все шары"""
    for ball in balls:
        pygame.draw.circle(screen, ball["color"], (int(ball["x"]), int(ball["y"])), ball["radius"])


def update_game():
    """Обновляет игровое состояние"""
    global score, missed, game_running

    # Движение корзины
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and basket["x"] > 0:
        basket["x"] -= basket["speed"]
    if keys[pygame.K_RIGHT] and basket["x"] < WIDTH - basket["width"]:
        basket["x"] += basket["speed"]

    # Движение шаров
    for ball in balls[:]:
        ball["y"] += ball["speed"]

        # Проверка столкновения с корзиной
        if (ball["y"] + ball["radius"] >= basket["y"] and
                basket["x"] <= ball["x"] <= basket["x"] + basket["width"]):
            balls.remove(ball)
            score += 1
            continue

        # Проверка выхода за пределы экрана
        if ball["y"] - ball["radius"] > HEIGHT:
            balls.remove(ball)
            missed += 1
            if missed >= 10:
                game_over()

    # Создание новых шаров
    if random.random() < 0.02:
        create_ball()


def game_over():
    """Завершение игры"""
    global game_running
    game_running = False
    print(f"Игра окончена! Счет: {score}")  # Можно заменить на окно сообщения


def reset_game():
    """Сброс игры"""
    global score, missed, balls
    score = 0
    missed = 0
    balls = []
    basket["x"] = WIDTH // 2 - 50


def draw_ui():
    """Отрисовка интерфейса"""
    score_text = font.render(f"Очки: {score}", True, (0, 0, 0))
    missed_text = font.render(f"Пропущено: {missed}/10", True, (0, 0, 0))
    screen.blit(score_text, (10, 10))
    screen.blit(missed_text, (10, 40))


# Кнопка "Начать игру"
start_button = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 - 25, 200, 50)
button_text = font.render("Начать игру", True, WHITE)

# Основной игровой цикл
running = True
while running:
    screen.fill(WHITE)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and not game_running:
            if start_button.collidepoint(event.pos):
                reset_game()
                game_running = True

    if game_running:
        update_game()
        draw_basket()
        draw_balls()
        draw_ui()
    else:
        pygame.draw.rect(screen, GREEN, start_button)
        screen.blit(button_text, (start_button.x + 20, start_button.y + 15))
        if score > 0:  # Показываем последний счет после проигрыша
            final_score = font.render(f"Последний счет: {score}", True, (0, 0, 0))
            screen.blit(final_score, (WIDTH // 2 - 100, HEIGHT // 2 - 80))

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()
sys.exit()