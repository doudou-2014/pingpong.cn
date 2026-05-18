import pygame
import sys
import random

pygame.init()
pygame.mixer.init()

# 窗口设置
W, H = 800, 600
win = pygame.display.set_mode((W, H))
pygame.display.set_caption("乒乓球对战游戏")
clock = pygame.time.Clock()
FPS = 60

# 颜色
BLACK = (0,0,0)
WHITE = (255,255,255)
BLUE = (0,100,255)
RED = (255,50,50)
GRAY = (80,80,80)

# 音效
hit_sound = pygame.mixer.Sound(pygame.mixer.SoundBuffer(bytes([0]*1000)))
score_sound = pygame.mixer.Sound(pygame.mixer.SoundBuffer(bytes([0]*1000)))

# 球拍
pad_w = 15
pad_h = 100
pad_speed = 8

# 球
ball_r = 12
ball_x = W//2
ball_y = H//2
bx = 7
by = 7

# 分数
p1_score = 0
p2_score = 0
win_point = 11

# 模式 0双人 1人机
game_mode = 0
game_start = False
game_over = False

# 玩家位置
p1_y = H//2 - pad_h//2
p2_y = H//2 - pad_h//2

# 字体
font_big = pygame.font.SysFont("simhei", 60)
font_mid = pygame.font.SysFont("simhei", 40)
font_sml = pygame.font.SysFont("simhei", 30)

def reset_ball():
    global ball_x,ball_y,bx,by
    ball_x = W//2
    ball_y = H//2
    bx *= -1
    by = random.choice([-6,6])

def draw_ui():
    win.fill(BLACK)
    pygame.draw.line(win,GRAY,(W//2,0),(W//2,H),2)
    pygame.draw.rect(win,BLUE,(10,p1_y,pad_w,pad_h))
    pygame.draw.rect(win,RED,(W-25,p2_y,pad_w,pad_h))
    pygame.draw.circle(win,WHITE,(int(ball_x),int(ball_y)),ball_r)

    # 分数
    s1 = font_mid.render(str(p1_score),True,BLUE)
    s2 = font_mid.render(str(p2_score),True,RED)
    win.blit(s1,(W//4,20))
    win.blit(s2,(3*W//4,20))

def start_menu():
    global game_mode,game_start
    while True:
        win.fill(BLACK)
        t1 = font_big.render("乒乓球对战",True,WHITE)
        t2 = font_mid.render("1. 双人对战",True,WHITE)
        t3 = font_mid.render("2. 人机对战",True,WHITE)
        tip = font_sml.render("按数字键选择模式",True,GRAY)
        win.blit(t1,(W//2-t1.get_width()//2,150))
        win.blit(t2,(W//2-t2.get_width()//2,280))
        win.blit(t3,(W//2-t3.get_width()//2,350))
        win.blit(tip,(W//2-tip.get_width()//2,450))
        pygame.display.update()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_1:
                    game_mode = 0
                    game_start = True
                    return
                if e.key == pygame.K_2:
                    game_mode = 1
                    game_start = True
                    return

def show_win(winner):
    while True:
        win.fill(BLACK)
        if winner == 1:
            text = font_big.render("蓝方胜利！",True,BLUE)
        else:
            text = font_big.render("红方胜利！",True,RED)
        back = font_sml.render("按ESC返回主页",True,WHITE)
        win.blit(text,(W//2-text.get_width()//2,H//2-50))
        win.blit(back,(W//2-back.get_width()//2,H//2+30))
        pygame.display.update()
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                return

# 主程序
while True:
    start_menu()
    # 重置对局
    p1_score = 0
    p2_score = 0
    p1_y = H//2 - pad_h//2
    p2_y = H//2 - pad_h//2
    reset_ball()
    game_over = False

    while not game_over:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # 玩家1 W S
        key = pygame.key.get_pressed()
        if key[pygame.K_w] and p1_y>0:
            p1_y -= pad_speed
        if key[pygame.K_s] and p1_y < H-pad_h:
            p1_y += pad_speed

        # 玩家2 / AI
        if game_mode == 0:
            if key[pygame.K_UP] and p2_y>0:
                p2_y -= pad_speed
            if key[pygame.K_DOWN] and p2_y < H-pad_h:
                p2_y += pad_speed
        else:
            # AI自动跟随
            if p2_y + pad_h//2 < ball_y - 8 and p2_y < H-pad_h:
                p2_y += pad_speed-2
            elif p2_y + pad_h//2 > ball_y +8 and p2_y>0:
                p2_y -= pad_speed-2

        # 球移动
        ball_x += bx
        ball_y += by

        # 上下反弹
        if ball_y-ball_r <=0 or ball_y+ball_r >=H:
            by *= -1

        # 球拍碰撞
        # 左拍
        if bx<0 and ball_x-ball_r<=25 and ball_x>15:
            if p1_y < ball_y < p1_y+pad_h:
                bx *= -1
                by = random.randint(-5,5)
        # 右拍
        if bx>0 and ball_x+ball_r>=W-25 and ball_x<W-15:
            if p2_y < ball_y < p2_y+pad_h:
                bx *= -1
                by = random.randint(-5,5)

        # 计分
        if ball_x < 0:
            p2_score +=1
            reset_ball()
        if ball_x > W:
            p1_score +=1
            reset_ball()

        # 判断胜负
        if p1_score >= win_point:
            show_win(1)
            game_over = True
        if p2_score >= win_point:
            show_win(2)
            game_over = True

        draw_ui()
        pygame.display.update()