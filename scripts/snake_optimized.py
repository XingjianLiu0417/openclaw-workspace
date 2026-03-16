"""
Snake Game - Optimized Version
Based on: https://github.com/techwithtim/Snake-Game

Optimizations:
1. Added direction check to prevent snake from reversing into itself
2. Optimized key handling - no longer nested loop
3. Added score tracking
"""

import math
import random
import pygame
import random
import tkinter as tk
from tkinter import messagebox

width = 500
height = 500

cols = 25
rows = 20


class cube():
    rows = 20
    w = 500
    
    def __init__(self, start, dirnx=1, dirny=0, color=(255,0,0)):
        self.pos = start
        self.dirnx = dirnx
        self.dirny = dirny  # "L", "R", "U", "D"
        self.color = color

    def move(self, dirnx, dirny):
        self.dirnx = dirnx
        self.dirny = dirny
        self.pos = (self.pos[0] + dirnx, self.pos[1] + dirny)

    def draw(self, surface, eyes=False):
        dis = self.w // self.rows
        i = self.pos[0]
        j = self.pos[1]
        
        pygame.draw.rect(surface, self.color, (i*dis+1, j*dis+1, dis-2, dis-2))
        
        if eyes:
            centre = dis // 2
            radius = 3
            circleMiddle = (i*dis + centre - radius, j*dis + 8)
            circleMiddle2 = (i*dis + dis - radius*2, j*dis + 8)
            pygame.draw.circle(surface, (0, 0, 0), circleMiddle, radius)
            pygame.draw.circle(surface, (0, 0, 0), circleMiddle2, radius)


class snake():
    body = []
    turns = {}
    
    def __init__(self, color, pos):
        """初始化蛇"""
        # pos 是网格坐标，如 (1,5)
        self.color = color
        self.head = cube(pos)
        self.body.append(self.head)
        self.dirnx = 0
        self.dirny = 1
    
    def move(self):
        """移动蛇并处理用户输入"""
        # 处理退出事件
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
        
        # 获取按键状态
        keys = pygame.key.get_pressed()
        
        # 检查方向键 - 加入反向检测防止直接掉头
        # 如果蛇正在向右移动(K_LEFT)，就不能让它向左(K_RIGHT)
        if keys[pygame.K_LEFT] and self.dirnx != 1:
            self.dirnx = -1
            self.dirny = 0
            self.turns[self.head.pos[:]] = [self.dirnx, self.dirny]
        elif keys[pygame.K_RIGHT] and self.dirnx != -1:
            self.dirnx = 1
            self.dirny = 0
            self.turns[self.head.pos[:]] = [self.dirnx, self.dirny]
        elif keys[pygame.K_UP] and self.dirny != 1:
            self.dirny = -1
            self.dirnx = 0
            self.turns[self.head.pos[:]] = [self.dirnx, self.dirny]
        elif keys[pygame.K_DOWN] and self.dirny != -1:
            self.dirny = 1
            self.dirnx = 0
            self.turns[self.head.pos[:]] = [self.dirnx, self.dirny]
        
        # 移动身体
        for i, c in enumerate(self.body):
            p = c.pos[:]
            if p in self.turns:
                turn = self.turns[p]
                c.move(turn[0], turn[1])
                # 到达拐点后移除记录
                if i == len(self.body) - 1:
                    self.turns.pop(p)
            else:
                # 继续沿当前方向移动
                c.move(c.dirnx, c.dirny)
        
        # 更新所有身体块的方向为跟随头部
        for i in range(1, len(self.body)):
            self.body[i].dirnx = self.body[i-1].dirnx
            self.body[i].dirny = self.body[i-1].dirny
    
    def reset(self, pos):
        """重置蛇到初始位置"""
        self.head = cube(pos)
        self.body = []
        self.body.append(self.head)
        self.turns = {}
        self.dirnx = 0
        self.dirny = 1

    def addCube(self):
        """在蛇尾添加一个新的方块"""
        tail = self.body[-1]
        dx, dy = tail.dirnx, tail.dirny

        if dx == 1 and dy == 0:
            self.body.append(cube((tail.pos[0]-1, tail.pos[1])))
        elif dx == -1 and dy == 0:
            self.body.append(cube((tail.pos[0]+1, tail.pos[1])))
        elif dx == 0 and dy == 1:
            self.body.append(cube((tail.pos[0], tail.pos[1]-1)))
        elif dx == 0 and dy == -1:
            self.body.append(cube((tail.pos[0], tail.pos[1]+1)))

        # 设置新方块的方向
        self.body[-1].dirnx = dx
        self.body[-1].dirny = dy
    
    def draw(self, surface):
        for i, c in enumerate(self.body):
            # 头部画眼睛
            if i == 0:
                c.draw(surface, True)
            else:
                c.draw(surface)


def redrawWindow():
    """刷新游戏窗口"""
    global win
    win.fill((0, 0, 0))
    drawGrid(width, rows, win)
    s.draw(win)
    snack.draw(win)
    pygame.display.update()


def drawGrid(w, rows, surface):
    """绘制网格线"""
    sizeBtwn = w // rows
    x = 0
    y = 0
    
    for _ in range(rows):
        x = x + sizeBtwn
        y = y + sizeBtwn
        pygame.draw.line(surface, (255, 255, 255), (x, 0), (x, w))
        pygame.draw.line(surface, (255, 255, 255), (0, y), (w, y))


def randomSnack(rows, item):
    """随机生成食物位置"""
    positions = item.body

    while True:
        x = random.randrange(1, rows-1)
        y = random.randrange(1, rows-1)
        
        # 确保食物不生成在蛇身上
        if len(list(filter(lambda z: z.pos == (x, y), positions))) > 0:
            continue
        else:
            break

    return (x, y)


def main():
    """主游戏循环"""
    global s, snack, win
    win = pygame.display.set_mode((width, height))
    pygame.display.set_caption("贪吃蛇 - 优化版")
    
    # 初始化蛇和食物
    s = snake((255, 0, 0), (10, 10))
    s.addCube()
    snack = cube(randomSnack(rows, s), color=(0, 255, 0))
    
    flag = True
    clock = pygame.time.Clock()
    score = 0
    
    while flag:
        pygame.time.delay(50)      # 控制帧率 (50ms = 20fps)
        clock.tick(10)            # 每秒10帧
        
        s.move()
        headPos = s.head.pos
        
        # 撞墙检测
        if headPos[0] >= 20 or headPos[0] < 0 or headPos[1] >= 20 or headPos[1] < 0:
            print(f"游戏结束! 最终得分: {score}")
            s.reset((10, 10))
            score = 0
        
        # 吃到食物
        if s.body[0].pos == snack.pos:
            s.addCube()
            snack = cube(randomSnack(rows, s), color=(0, 255, 0))
            score += 1
        
        # 撞自己检测
        for x in range(len(s.body)):
            if s.body[x].pos in list(map(lambda z: z.pos, s.body[x+1:])):
                print(f"游戏结束! 最终得分: {score}")
                s.reset((10, 10))
                score = 0
                break
        
        redrawWindow()

main()
