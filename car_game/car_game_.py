import pygame
import random

clock = pygame.time.Clock()

pygame.init()

width = 541
height = 670
screen = pygame.display.set_mode((width, height))

pygame.display.set_caption('2D arcade game with a car')

try:
    main = pygame.image.load('images/road_race.png').convert()
    main_car = pygame.image.load('images/main_car.png').convert_alpha()
    car = pygame.image.load('images/car.png').convert_alpha()
    car2 = pygame.image.load('images/car2.png').convert_alpha()
    car3 = pygame.image.load('images/car3.png').convert_alpha()
    car4 = pygame.image.load('images/car4.png').convert_alpha()
    restart_screen = pygame.image.load('images/restart_screen.png').convert()
    sound = pygame.mixer.Sound('music/music_screen.mp3')

except pygame.error as e:
    print(f"Ошибка загрузки изображений: {e}")
    pygame.quit()
    exit()

main_y = 0
current_fps = 0
player_speed = 5
player_x = height * 0.44

car_names = [car, car2, car3, car4]
car_x = [63, 160, 270, 370]
car_y = [-237]

car_timer = pygame.USEREVENT + 1
pygame.time.set_timer(car_timer, 2000)

car_timer_1000 = pygame.USEREVENT + 2
pygame.time.set_timer(car_timer_1000, 1750)

car_timer_1400 = pygame.USEREVENT + 3
pygame.time.set_timer(car_timer_1400, 1500)

car_timer_1800 = pygame.USEREVENT + 4
pygame.time.set_timer(car_timer_1800, 1300)

car_timer_8000 = pygame.USEREVENT + 5
pygame.time.set_timer(car_timer_1800, 1200)

music_timer = pygame.USEREVENT + 10
pygame.time.set_timer(music_timer, 96000)

car_ = []
car_xx = []
car_yy = []

fps_text = pygame.font.Font('fonts/Inter_18pt-Black.ttf', 25)
score_text = pygame.font.Font('fonts/Inter_18pt-Bold.ttf', 34)
record_score_text = pygame.font.Font('fonts/Inter_18pt-Bold.ttf', 34)

lose_text = pygame.font.Font('fonts/Inter_18pt-Black.ttf', 40)
lose_label = lose_text.render('ИГРА ОКОНЧЕНА', True, 'white')

restart_text = pygame.font.Font('fonts/Inter_18pt-Black.ttf', 34)
restart_label = restart_text.render('НАЧАТЬ ЗАНОВО', True, 'red')
restart_label_rect = restart_label.get_rect(topleft=(124, 457))

score = 0
record_score = 0

cars_remove = []

sound.play()

gameplay = True
running = True

while running:
    screen.blit(main, (0, main_y))
    screen.blit(main, (0, main_y - 670))
    screen.blit(main_car, (player_x, 500))

    fps_label = fps_text.render(f'{current_fps:.0f} FPS', False, 'black')
    screen.blit(fps_label, (20, 10))

    if gameplay:
        player_rect = main_car.get_rect(topleft=(player_x, 500))

        for i in range(len(car_)):
            screen.blit(car_[i], (car_xx[i], car_yy[i]))

        for i in range(len(car_yy)):
            if 50 <= score < 100:
                car_yy[i] += 3.05
            elif 100 <= score < 150:
                car_yy[i] += 3.1
            elif 150 <= score < 200:
                car_yy[i] += 3.15
            elif 250 <= score < 300:
                car_yy[i] += 3.2
            elif 300 <= score < 600:
                car_yy[i] += 3.3
            elif 600 <= score < 900:
                car_yy[i] += 3.45
            elif 900 <= score < 1000:
                car_yy[i] += 3.6
            elif 1000 <= score < 1200:
                car_yy[i] += 4
            elif 1200 <= score < 1400:
                car_yy[i] += 4.3
                car_timer = car_timer_1000
            elif 1400 <= score < 1600:
                car_yy[i] += 4.6
                car_timer = car_timer_1000
            elif 1600 <= score < 1800:
                car_yy[i] += 5
                car_timer = car_timer_1400
            elif 1800 <= score < 2200:
                car_yy[i] += 5.4
                car_timer = car_timer_1400
            elif 2200 <= score < 2600:
                car_yy[i] += 5.6
                car_timer = car_timer_1400
            elif 2600 <= score < 3000:
                car_yy[i] += 5.8
                car_timer = car_timer_1800
            elif 3000 <= score < 3400:
                car_yy[i] += 6
                car_timer = car_timer_1800
            elif 3400 <= score < 3800:
                car_yy[i] += 6.2
                car_timer = car_timer_1800
            elif 3800 <= score < 8000:
                car_yy[i] += 6.25
                car_timer = car_timer_1800
            elif 8000 <= score:
                car_yy[i] += 6.6
                car_timer = car_timer_8000
            else:
                car_yy[i] += 3

        for i in range(len(car_)):
            car_rect = car_[i].get_rect(topleft=(car_xx[i], car_yy[i]))

            if player_rect.colliderect(car_rect):
                gameplay = False

        for i in reversed(cars_remove):
            if len(cars_remove) > 1:
                car_.pop(i)
                car_xx.pop(i)
                car_yy.pop(i)
        cars_remove.clear()
        for e in car_yy:
            if e >= 900:
                n = car_yy.index(e)
                if n not in cars_remove:
                    cars_remove.append(n)

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and player_x > 57:
            player_x -= player_speed
        elif keys[pygame.K_RIGHT] and player_x < 399:
            player_x += player_speed

        main_y += 2
        score += 0.2

        score_label = score_text.render(f'Ваш счёт: {score:.0f}', True, 'black')

        screen.blit(score_label,(150, 20))

        if main_y == 670:
            main_y = 0
    else:
        score_label = score_text.render(f'Ваш счёт: {score:.0f}', True, 'white')

        record_score_label = record_score_text.render(f'Ваш рекорд: {record_score:.0f}', True, 'white')

        if score > record_score:
            record_score = score

        screen.fill('black')
        screen.blit(lose_label, (100, 100))
        screen.blit(restart_screen, (100, 450))
        screen.blit(restart_label, (124, 457))
        screen.blit(score_label, (124, 220))
        screen.blit(record_score_label, (124, 300))

        mouse = pygame.mouse.get_pos()
        if restart_label_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
            gameplay = True
            player_x = height * 0.44
            score = 0
            car_.clear()
            car_xx.clear()
            car_yy.clear()

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
        if event.type == car_timer:
            for i in range(1):
                a = random.choice(car_names)
                car_.insert(-1, a)
                b = random.choice(car_x)
                car_xx.insert(-1, b)
                c = car_y[0]
                car_yy.insert(-1, c)

                if score >= 500:
                    aa = random.choice(car_names)
                    car_.insert(-1, aa)
                    bb = random.choice(car_x)
                    while bb == b:
                        bb = random.choice(car_x)
                    car_xx.insert(-1, bb)
                    cc = car_y[0]
                    car_yy.insert(-1, cc)

        if event.type == music_timer:
            sound.play()

    clock.tick(60)
    current_fps = clock.get_fps()
