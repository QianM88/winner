import pygame
import sys

# 初始化 Pygame
pygame.init()

# 设置窗口尺寸
screen_width, screen_height = 800, 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Pygame 示例")

# 颜色定义
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# 游戏主循环
clock = pygame.time.Clock()
running = True

# 矩形位置和速度
rect_x, rect_y = 100, 100
rect_speed = 5

while running:
    # 处理事件
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    # 获取按键状态
    keys = pygame.key.get_pressed()
    print(type(keys))
    if keys[pygame.K_LEFT]:
        #print(keys)
        print(pygame.K_LEFT)
        print(keys[pygame.K_LEFT])
        rect_x -= rect_speed
    if keys[pygame.K_RIGHT]:
        rect_x += rect_speed
    if keys[pygame.K_UP]:
        rect_y -= rect_speed
    if keys[pygame.K_DOWN]:
        rect_y += rect_speed
    
    # 填充背景色
    screen.fill(WHITE)
    
    # 绘制图形
    pygame.draw.rect(screen, RED, (rect_x, rect_y, 50, 50))
    #pygame.draw.circle(screen, BLUE, (400, 300), 30)
    
    # 更新显示
    #pygame.display.flip()
    
    # 控制帧率
    clock.tick(60)

# 退出游戏
pygame.quit()
sys.exit()