# -*- coding: utf-8 -*-
"""
实验五  turtle 绘图与分支结构综合练习

任务一：绘制五星红旗（红底 + 一颗大五角星 + 四颗小五角星）
任务二：绘制随机雪花（白色积雪 + 彩色雪花）
任务三：判断闰年（input 输入年份，if-elif-else 判断，print 输出结果）

按照实验要求，每个任务封装成一个函数，再由主函数 main() 依次调用。
"""

import turtle
from random import randint, choice


# ==================== 任务一：绘制五星红旗 ====================
def draw_rectangle(center_x, center_y, width, height):
    """以 (center_x, center_y) 为中心，绘制一个实心矩形。"""
    turtle.penup()
    turtle.goto(center_x - width / 2, center_y - height / 2)
    turtle.setheading(0)                 # 画笔朝右，从左下角开始画
    turtle.pendown()
    turtle.pencolor("red")
    turtle.fillcolor("red")
    turtle.begin_fill()
    for i in range(2):                   # 长、宽各画两次
        turtle.forward(width)
        turtle.left(90)
        turtle.forward(height)
        turtle.left(90)
    turtle.end_fill()
    turtle.penup()


def draw_star(center_x, center_y, radius, ref_x=None, ref_y=None):
    """以 (center_x, center_y) 为中心、radius 为外接圆半径，绘制金色五角星。

    不给出参考点时，五角星正着画（一个角朝上）；
    给出参考点 (ref_x, ref_y) 时，五角星的一个角指向该参考点。
    """
    # 1. 先确定第一个顶点的方向：正着画朝上，倾斜画则朝向参考点
    turtle.penup()
    turtle.goto(center_x, center_y)
    if ref_x is None:
        turtle.setheading(90)
    else:
        turtle.left(turtle.towards(ref_x, ref_y) - turtle.heading())
    start = turtle.heading()

    # 2. 依次求出五角星的 10 个顶点：外顶点在外接圆上（半径 radius），
    #    内顶点在 0.382 倍半径的圆上，相邻两个顶点之间相隔 36 度
    points = []
    for i in range(10):
        if i % 2 == 0:
            d = radius                  # 外顶点
        else:
            d = 0.382 * radius          # 内顶点
        turtle.penup()
        turtle.goto(center_x, center_y)
        turtle.setheading(start - 36 * i)
        turtle.forward(d)
        points.append(turtle.pos())

    # 3. 依次连接 10 个顶点，围成的图形就是五角星，填充金色
    turtle.goto(points[0])
    turtle.pendown()
    turtle.pencolor("gold")
    turtle.fillcolor("gold")
    turtle.begin_fill()
    for p in points:
        turtle.goto(p)
    turtle.end_fill()
    turtle.penup()


def draw_flag(width=450):
    """绘制五星红旗。

    width 为旗面宽度（默认 450 像素），改变 width 即可整体缩放旗面。
    旗面长宽比固定为 3:2：示例图左上角画的 15×10 格网格只占旗面的一半，
    所以整面旗按 30×20 个方格定位。
    大五角星：中心 (5, 5)，外接圆半径 3 格；
    小五角星：中心 (10, 2)、(12, 4)、(12, 7)、(10, 9)，外接圆半径 1 格。
    """
    unit = width / 30                    # 一个方格的边长
    height = 20 * unit                   # 旗面高度（宽:高 = 3:2）

    turtle.setup(width + 100, height + 100)
    turtle.title("五星红旗")
    turtle.bgcolor("white")
    turtle.speed(0)                      # 画得最快
    turtle.delay(0)                      # 取消绘图延迟，程序运行更快
    turtle.hideturtle()

    draw_rectangle(0, 0, width, height)  # 1. 红色旗面

    # 2. 大五角星：中心在左上角起第 5 格、第 5 格处，外接圆半径为 3 格
    big_x = -width / 2 + 5 * unit
    big_y = height / 2 - 5 * unit
    draw_star(big_x, big_y, 3 * unit)

    # 3. 四颗小五角星：先给出中心位置（方格坐标），外接圆半径为 1 格，
    #    每颗小星都有一个角指向大五角星的中心
    positions = [(10, 2), (12, 4), (12, 7), (10, 9)]
    for gx, gy in positions:
        draw_star(-width / 2 + gx * unit, height / 2 - gy * unit,
                  unit, big_x, big_y)


# ==================== 任务二：绘制随机雪花 ====================
def draw_snowflake(x, y, size, dens, color):
    """在 (x, y) 处画一片雪花：dens 条长为 size 的线段绕中心均匀排开。"""
    turtle.penup()
    turtle.goto(x, y)
    turtle.setheading(randint(0, 359))   # 随机旋转，让每片雪花方向都不同
    turtle.pencolor(color)
    turtle.pensize(randint(1, 3))        # 随机线条粗细
    turtle.pendown()
    for i in range(dens):                # 画一条线，再转一个角度
        turtle.forward(size)
        turtle.backward(size)
        turtle.right(360 / dens)
    turtle.penup()


def draw_snow(width=600, height=480, count=60):
    """绘制随机雪花：下方是白色积雪，上方是彩色雪花。

    count 为雪花片数；改 colors 列表可换雪花颜色，改 dens 可换雪花样式。
    """
    turtle.setup(width, height)
    turtle.title("随机雪花")
    turtle.bgcolor("black")
    turtle.speed(0)                      # 画得最快
    turtle.delay(0)                      # 取消绘图延迟，程序运行更快
    turtle.hideturtle()

    # 1. 白色积雪：在画面下方随机位置画线段，越靠近底部颜色越亮
    for i in range(100):
        turtle.pensize(randint(2, 6))            # 随机线条粗细
        x = randint(-width // 2 + 20, width // 2 - 90)
        y = randint(-height // 2 + 20, -20)
        c = -y / (height / 2)                    # 由高度算颜色的深浅
        turtle.pencolor((c, c, c))
        turtle.penup()
        turtle.goto(x, y)
        turtle.pendown()
        turtle.forward(randint(30, 80))          # 随机长度

    # 2. 彩色雪花：在积雪上方随机取位置、大小、边数、颜色
    colors = ["white", "red", "orange", "yellow", "lime", "cyan", "pink", "magenta"]
    for i in range(count):
        x = randint(-width // 2 + 30, width // 2 - 50)
        y = randint(-height // 2 + 90, height // 2 - 40)
        size = randint(8, 22)
        dens = choice([4, 5, 6, 8, 10, 12])
        draw_snowflake(x, y, size, dens, choice(colors))


# ==================== 任务三：判断闰年 ====================
def judge_leap_year():
    """输入一个年份，用 if-elif-else 判断并输出它是不是闰年。"""
    year = int(input("请输入一个年份："))
    if year % 4 == 0 and year % 100 != 0:     # 能被 4 整除但不能被 100 整除
        print(str(year) + "是闰年")
    elif year % 400 == 0:                     # 能被 400 整除
        print(str(year) + "是闰年")
    else:
        print(str(year) + "不是闰年")


# ==================== 主函数 ====================
def main():
    draw_flag(450)                            # 任务一：五星红旗
    input("五星红旗绘制完成，按回车键继续绘制雪花……")

    turtle.clear()                            # 清空画布，准备画雪花
    draw_snow()                               # 任务二：随机雪花
    input("雪花绘制完成，按回车键继续判断闰年……")

    judge_leap_year()                         # 任务三：闰年判断
    turtle.done()                             # 保持窗口，关闭窗口后程序结束


if __name__ == "__main__":
    main()
