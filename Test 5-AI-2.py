import turtle
import math
import random

def draw_star(cx, cy, r, color, ref_x=None, ref_y=None):
    turtle.penup()
    turtle.goto(cx, cy)
    
    if ref_x is not None and ref_y is not None:
        angle = math.degrees(math.atan2(ref_y - cy, ref_x - cx))
    else:
        angle = 90

    pts = []
    for i in range(5):
        rad = math.radians(angle + i * 72)
        pts.append((cx + r * math.cos(rad), cy + r * math.sin(rad)))

    order = [0, 2, 4, 1, 3, 0]
    turtle.goto(pts[order[0]][0], pts[order[0]][1])
    turtle.pendown()
    turtle.color(color)
    turtle.begin_fill()
    for idx in order[1:]:
        turtle.goto(pts[idx][0], pts[idx][1])
    turtle.end_fill()
    turtle.penup()

def task1_flag():
    print("\n--- 开始绘制五星红旗 ---")
    try:
        turtle.clearscreen()
    except turtle.Terminator:
        return
        
    turtle.setup(width=800, height=600)
    turtle.tracer(0)
    turtle.hideturtle()

    # 绘制红色背景
    turtle.penup()
    turtle.goto(-150, 100)
    turtle.pendown()
    turtle.color("red")
    turtle.begin_fill()
    for _ in range(2):
        turtle.forward(300)
        turtle.right(90)
        turtle.forward(200)
        turtle.right(90)
    turtle.end_fill()

    # 绘制五角星
    draw_star(-50, 0, 60, "yellow")
    ref_x, ref_y = -50, 0
    draw_star(50, 60, 20, "yellow", ref_x, ref_y)
    draw_star(90, 20, 20, "yellow", ref_x, ref_y)
    draw_star(90, -40, 20, "yellow", ref_x, ref_y)
    draw_star(50, -80, 20, "yellow", ref_x, ref_y)

    turtle.update()
    print("绘制完成！【请勿关闭画图窗口】，直接在控制台按回车键继续...")
    input()

def task2_snowflake():
    print("\n--- 开始绘制随机雪花 ---")
    try:
        turtle.clearscreen()
    except turtle.Terminator:
        return

    turtle.setup(width=800, height=600)
    turtle.tracer(0)
    turtle.bgcolor("black")
    turtle.colormode(255)
    turtle.hideturtle()

    # 绘制积雪
    for _ in range(80):
        turtle.penup()
        turtle.goto(random.randint(-400, 400), random.randint(-300, -100))
        turtle.pendown()
        turtle.color(random.choice(["white", "gray", "lightgray"]))
        turtle.pensize(random.choice([2, 3, 4]))
        turtle.forward(random.randint(20, 80))

    # 绘制彩色雪花
    colors = ["red", "green", "blue", "yellow", "purple", "cyan", "orange", "pink", "white"]
    for _ in range(60):
        turtle.penup()
        turtle.goto(random.randint(-400, 400), random.randint(-100, 300))
        turtle.pendown()
        turtle.color(random.choice(colors))
        turtle.pensize(2)
        size = random.randint(5, 20)
        
        for _ in range(8):
            turtle.forward(size)
            turtle.backward(size)
            turtle.right(45)

    turtle.update()
    print("绘制完成！【请勿关闭画图窗口】，直接在控制台按回车键继续...")
    input()

def task3_leap_year():
    print("\n--- 开始判断闰年 ---")
    year_input = input("请输入一个年份: ")
    
    if not year_input.isdigit():
        print("输入无效！请输入正确的正整数年份。")
        return
        
    year = int(year_input)
    if year % 400 == 0:
        print(f"{year}是闰年")
    elif year % 100 == 0:
        print(f"{year}不是闰年")
    elif year % 4 == 0:
        print(f"{year}是闰年")
    else:
        print(f"{year}不是闰年")

def main():
    try:
        task1_flag()
        task2_snowflake()
        task3_leap_year()
        print("\n所有任务执行完毕！")
        turtle.done()
    except turtle.Terminator:
        print("\n画图窗口被关闭，程序已停止。")

if __name__ == "__main__":
    main()