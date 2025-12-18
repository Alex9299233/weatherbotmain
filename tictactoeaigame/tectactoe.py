import pygame
import random
import time

clock = pygame.time.Clock()

pygame.init()

width = 500
height = 500
screen = pygame.display.set_mode((width, height))

pygame.display.set_caption('tictactoe')

try:
    main = pygame.image.load('images/phontictactoe.png').convert()
    cross = pygame.image.load('images/cross.png').convert_alpha()
    zeros = pygame.image.load('images/zeros.png').convert_alpha()
    box = pygame.image.load('images/box1.png').convert()
    restart = pygame.image.load('images/restart.png').convert()
    study = pygame.image.load('images/study.png').convert_alpha()

except pygame.error as e:
    print(f"Ошибка загрузки изображений: {e}")
    pygame.quit()
    exit()

fps_text = pygame.font.Font('fonts/Inter_18pt-Black.ttf', 15)
win_font = pygame.font.Font('fonts/Inter_18pt-Black.ttf', 40)
study_ai_font = pygame.font.Font('fonts/Inter_18pt-Black.ttf', 40)

current_fps = 0

b1 = 0
b2 = 0
b3 = 0
b4 = 0
b5 = 0
b6 = 0
b7 = 0
b8 = 0
b9 = 0

blist = [b1, b2, b3, b4, b5, b6, b7, b8, b9]
clist = []
t = 0
boxs = []
winner = 0
computer_moved = False
study_ai_text_timer = False
ttt = False
player_moved = True

timer = pygame.USEREVENT + 1
pygame.time.set_timer(timer, 2000)

def check_winner():
    if b1 == b2 == b3 != 0:
        return b1
    if b4 == b5 == b6 != 0:
        return b4
    if b7 == b8 == b9 != 0:
        return b7

    # Вертикальные линии
    if b1 == b4 == b7 != 0:
        return b1
    if b2 == b5 == b8 != 0:
        return b2
    if b3 == b6 == b9 != 0:
        return b3

    # Диагонали
    if b1 == b5 == b9 != 0:
        return b1
    if b3 == b5 == b7 != 0:
        return b3

    return 0

def get_available_moves():
    available = []
    if b1 == 0: available.append(1)
    if b2 == 0: available.append(2)
    if b3 == 0: available.append(3)
    if b4 == 0: available.append(4)
    if b5 == 0: available.append(5)
    if b6 == 0: available.append(6)
    if b7 == 0: available.append(7)
    if b8 == 0: available.append(8)
    if b9 == 0: available.append(9)
    return available

def check_moves():
    ai_moves = []
    if b1 + b2 + b3 == 2 and b1 != 2 and b2 != 2 and b3 != 2:
        if b1 == 0: ai_moves.append(1)
        elif b2 == 0: ai_moves.append(2)
        elif b3 == 0: ai_moves.append(3)
    if b4 + b5 + b6 == 2 and b4 != 2 and b5 != 2 and b6 != 2:
        if b4 == 0: ai_moves.append(4)
        elif b5 == 0: ai_moves.append(5)
        elif b6 == 0: ai_moves.append(6)
    if b7 + b8 + b9 == 2 and b7 != 2 and b8 != 2 and b9 != 2:
        if b7 == 0: ai_moves.append(7)
        elif b8 == 0: ai_moves.append(8)
        elif b9 == 0: ai_moves.append(9)

    # Вертикальные линии
    if b1 + b4 + b7 == 2 and b1 != 2 and b4 != 2 and b7 != 2:
        if b1 == 0: ai_moves.append(1)
        elif b4 == 0: ai_moves.append(4)
        elif b7 == 0: ai_moves.append(7)
    if b2 + b5 + b8 == 2 and b2 != 2 and b5 != 2 and b8 != 2:
        if b2 == 0: ai_moves.append(2)
        elif b5 == 0: ai_moves.append(5)
        elif b8 == 0: ai_moves.append(8)
    if b3 + b6 + b9 == 2 and b3 != 2 and b6 != 2 and b9 != 2:
        if b3 == 0: ai_moves.append(3)
        elif b6 == 0: ai_moves.append(6)
        elif b9 == 0: ai_moves.append(9)

    # Диагонали
    if b1 + b5 + b9 == 2 and b1 != 2 and b5 != 2 and b9 != 2:
        if b1 == 0: ai_moves.append(1)
        elif b5 == 0: ai_moves.append(5)
        elif b9 == 0: ai_moves.append(9)
    if b3 + b5 + b7 == 2 and b3 != 2 and b2 != 2 and b7 != 2:
        if b3 == 0: ai_moves.append(3)
        elif b5 == 0: ai_moves.append(5)
        elif b7 == 0: ai_moves.append(7)

    return ai_moves

def check_win_moves():
    ai_win_moves = []
    if b1 + b2 + b3 == 4 and b1 != 1 and b2 != 1 and b3 != 1:
        if b1 == 0: ai_win_moves.append(1)
        elif b2 == 0: ai_win_moves.append(2)
        elif b3 == 0: ai_win_moves.append(3)
    if b4 + b5 + b6 == 4 and b4 != 1 and b5 != 1 and b6 != 1:
        if b4 == 0: ai_win_moves.append(4)
        elif b5 == 0: ai_win_moves.append(5)
        elif b6 == 0: ai_win_moves.append(6)
    if b7 + b8 + b9 == 4 and b7 != 1 and b8 != 1 and b9 != 1:
        if b7 == 0: ai_win_moves.append(7)
        elif b8 == 0: ai_win_moves.append(8)
        elif b9 == 0: ai_win_moves.append(9)

    # Вертикальные линии
    if b1 + b4 + b7 == 4 and b1 != 1 and b4 != 1 and b7 != 1:
        if b1 == 0: ai_win_moves.append(1)
        elif b4 == 0: ai_win_moves.append(4)
        elif b7 == 0: ai_win_moves.append(7)
    if b2 + b5 + b8 == 4 and b2 != 1 and b5 != 1 and b8 != 1:
        if b2 == 0: ai_win_moves.append(2)
        elif b5 == 0: ai_win_moves.append(5)
        elif b8 == 0: ai_win_moves.append(8)
    if b3 + b6 + b9 == 4 and b3 != 1 and b6 != 1 and b9 != 1:
        if b3 == 0: ai_win_moves.append(3)
        elif b6 == 0: ai_win_moves.append(6)
        elif b9 == 0: ai_win_moves.append(9)

    # Диагонали
    if b1 + b5 + b9 == 4 and b1 != 1 and b5 != 1 and b9 != 1:
        if b1 == 0: ai_win_moves.append(1)
        elif b5 == 0: ai_win_moves.append(5)
        elif b9 == 0: ai_win_moves.append(9)
    if b3 + b5 + b7 == 4 and b3 != 1 and b2 != 1 and b7 != 1:
        if b3 == 0: ai_win_moves.append(3)
        elif b5 == 0: ai_win_moves.append(5)
        elif b7 == 0: ai_win_moves.append(7)

    return ai_win_moves


gameplay = True
running = True

while running:
    screen.blit(main, (0, 0))

    fps_label = fps_text.render(f'{current_fps:.0f} FPS', False, 'black')

    screen.blit(restart, (440, 10))
    screen.blit(study, (240, 10))
    screen.blit(fps_label, (10, 10))

    a = len(boxs)

    if a % 2 == 0:
        t = 2
    else:
        t = 0

    if a == 9 and winner == 0:
        win_text = win_font.render('Ничья!', True, 'black')
        text_rect = win_text.get_rect(center=(width // 2, height // 2))
        screen.blit(win_text, text_rect)

    if b1 == 1:
        screen.blit(cross, (120, 180))
    elif b1 == 2:
        screen.blit(zeros, (120, 180))
    if b2 == 1:
        screen.blit(cross, (220, 180))
    elif b2 == 2:
        screen.blit(zeros, (220, 180))
    if b3 == 1:
        screen.blit(cross, (320, 180))
    elif b3 == 2:
        screen.blit(zeros, (320, 180))
    if b4 == 1:
        screen.blit(cross, (120, 280))
    elif b4 == 2:
        screen.blit(zeros, (120, 280))
    if b5 == 1:
        screen.blit(cross, (220, 280))
    elif b5 == 2:
        screen.blit(zeros, (220, 280))
    if b6 == 1:
        screen.blit(cross, (320, 280))
    elif b6 == 2:
        screen.blit(zeros, (320, 280))
    if b7 == 1:
        screen.blit(cross, (120, 380))
    elif b7 == 2:
        screen.blit(zeros, (120, 380))
    if b8 == 1:
        screen.blit(cross, (220, 380))
    elif b8 == 2:
        screen.blit(zeros, (220, 380))
    if b9 == 1:
        screen.blit(cross, (320, 380))
    elif b9 == 2:
        screen.blit(zeros, (320, 380))
    box1 = box.get_rect(topleft=(120, 180))
    box2 = box.get_rect(topleft=(220, 180))
    box3 = box.get_rect(topleft=(320, 180))
    box4 = box.get_rect(topleft=(120, 280))
    box5 = box.get_rect(topleft=(220, 280))
    box6 = box.get_rect(topleft=(320, 280))
    box7 = box.get_rect(topleft=(120, 380))
    box8 = box.get_rect(topleft=(220, 380))
    box9 = box.get_rect(topleft=(320, 380))
    restartcoll = restart.get_rect(topleft=(440, 10))
    studycoll = study.get_rect(topleft=(240, 10))

    mouse = pygame.mouse.get_pos()
    if restartcoll.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
        b1 = 0
        b2 = 0
        b3 = 0
        b4 = 0
        b5 = 0
        b6 = 0
        b7 = 0
        b8 = 0
        b9 = 0
        t = 0
        boxs.clear()
        winner = 0
        gameplay = True
        computer_moved = True
        player_moved = True

    if gameplay:
        if study_ai_text_timer:
            study_ai_text = study_ai_font.render('ИИ думает...', True, 'black')
            screen.blit(study_ai_text, (150, 65))

        if t == 0 and not computer_moved:
            study_ai_text_timer = True
            ttt = True

        if box1.collidepoint(mouse) and pygame.mouse.get_pressed()[0] and b1 == 0 and player_moved:
            if t == 2:
                b1 = 1
            else:
                b1 = 2
            boxs.append(b1)
            winner = check_winner()
            if winner != 0:
                gameplay = False
            computer_moved = False
            player_moved = False

        if box2.collidepoint(mouse) and pygame.mouse.get_pressed()[0] and b2 == 0 and player_moved:
            if t == 2:
                b2 = 1
            else:
                b2 = 2
            boxs.append(b2)
            winner = check_winner()
            if winner != 0:
                gameplay = False
            computer_moved = False
            player_moved = False

        if box3.collidepoint(mouse) and pygame.mouse.get_pressed()[0] and b3 == 0 and player_moved:
            if t == 2:
                b3 = 1
            else:
                b3 = 2
            boxs.append(b3)
            winner = check_winner()
            if winner != 0:
                gameplay = False
            computer_moved = False
            player_moved = False

        if box4.collidepoint(mouse) and pygame.mouse.get_pressed()[0] and b4 == 0 and player_moved:
            if t == 2:
                b4 = 1
            else:
                b4 = 2
            boxs.append(b4)
            winner = check_winner()
            if winner != 0:
                gameplay = False
            computer_moved = False
            player_moved = False

        if box5.collidepoint(mouse) and pygame.mouse.get_pressed()[0] and b5 == 0 and player_moved:
            if t == 2:
                b5 = 1
            else:
                b5 = 2
            boxs.append(b5)
            winner = check_winner()
            if winner != 0:
                gameplay = False
            computer_moved = False
            player_moved = False

        if box6.collidepoint(mouse) and pygame.mouse.get_pressed()[0] and b6 == 0 and player_moved:
            if t == 2:
                b6 = 1
            else:
                b6 = 2
            boxs.append(b6)
            winner = check_winner()
            if winner != 0:
                gameplay = False
            computer_moved = False
            player_moved = False

        if box7.collidepoint(mouse) and pygame.mouse.get_pressed()[0] and b7 == 0 and player_moved:
            if t == 2:
                b7 = 1
            else:
                b7 = 2
            boxs.append(b7)
            winner = check_winner()
            if winner != 0:
                gameplay = False
            computer_moved = False
            player_moved = False

        if box8.collidepoint(mouse) and pygame.mouse.get_pressed()[0] and b8 == 0 and player_moved:
            if t == 2:
                b8 = 1
            else:
                b8 = 2
            boxs.append(b8)
            winner = check_winner()
            if winner != 0:
                gameplay = False
            computer_moved = False
            player_moved = False

        if box9.collidepoint(mouse) and pygame.mouse.get_pressed()[0] and b9 == 0 and player_moved:
            if t == 2:
                b9 = 1
            else:
                b9 = 2
            boxs.append(b9)
            winner = check_winner()
            if winner != 0:
                gameplay = False
            computer_moved = False
            player_moved = False

    else:
        if winner == 1:
            win_text = win_font.render('Вы победили!', True, 'black')
        else:
            win_text = win_font.render('ИИ победил!', True, 'black')

        text_rect = win_text.get_rect(center=(width // 2, height // 2))
        screen.blit(win_text, text_rect)

    pygame.display.update()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            pygame.quit()
        if event.type == timer and not computer_moved and ttt:
            aim = check_moves()
            cam = check_win_moves()
            c = len(cam)
            m = len(aim)
            print('good')

            if c != 0:
                ar = random.choice(cam)
                print('if:')
                print(ar)
            elif m != 0:
                ar = random.choice(aim)
                print('elif:')
                print(ar)
            else:
                print('else:')
                avairable = get_available_moves()
                print(avairable)
                if len(avairable) != 0:
                    ar = random.choice(avairable)
                    print(ar)
            study_ai_text_timer = False
            if ar == 1: b1 = 2
            if ar == 2: b2 = 2
            if ar == 3: b3 = 2
            if ar == 4: b4 = 2
            if ar == 5: b5 = 2
            if ar == 6: b6 = 2
            if ar == 7: b7 = 2
            if ar == 8: b8 = 2
            if ar == 9: b9 = 2
            boxs.append(2)
            winner = check_winner()
            if winner != 0:
                gameplay = False
            computer_moved = True
            ttt = False
            player_moved = True

    clock.tick(60)
    current_fps = clock.get_fps()
