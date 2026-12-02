import turtle
import math
import random

def draw_star(cx, cy, R, color, ref_x=None, ref_y=None):
    """绘制完美实心五角星（10个外轮廓顶点，避免中间空心）"""
    turtle.penup()
    turtle.goto(cx, cy)
    
    # 计算初始角度（默认朝上90度；若给了参考点，则指向参考点）
    if ref_x is not None and ref_y is not None:
        angle_rad = math.atan2(ref_y - cy, ref_x - cx)
        angle_deg = math.degrees(angle_rad)
    else:
        angle_deg = 90

    r = R * 0.381966 # 内接圆与外接圆半径的黄金比例
    pts = []

    # 交替计算5个外凸角和5个内凹角的坐标
    for i in range(10):
        radius = R if i % 2 == 0 else r
        theta = math.radians(angle_deg + i * 36)
        pts.append((cx + radius * math.cos(theta), cy + radius * math.sin(theta)))

    turtle.goto(pts[0][0], pts[0][1])
    turtle.pendown()
    turtle.color(color)
    turtle.begin_fill()
    for pt in pts[1:]:
        turtle.goto(pt[0], pt[1])
    turtle.goto(pts[0][0], pts[0][1])
    turtle.end_fill()
    turtle.penup()

def task1_flag():
    """任务一：绘制五星红旗"""
    print("\n--- 开始绘制五星红旗 ---")
    try:
        turtle.clearscreen()
    except turtle.Terminator:
        return
        
    turtle.setup(width=800, height=600)
    turtle.tracer(0)
    turtle.hideturtle()

    # 设定旗面尺寸：宽600，高400 (严格遵循3:2比例)
    W, H = 600, 400
    start_x, start_y = -W/2, H/2  # 左上角起始点 (-300, 200)
    grid = W / 15                 # 每个网格的边长 (40)

    # 1. 绘制红色背景
    turtle.penup()
    turtle.goto(start_x, start_y)
    turtle.pendown()
    turtle.color("red")
    turtle.begin_fill()
    for _ in range(2):
        turtle.forward(W)
        turtle.right(90)
        turtle.forward(H)
        turtle.right(90)
    turtle.end_fill()
    turtle.penup()

    # 2. 绘制大五角星 (中心位于左起5格，上起5格)
    cx, cy = start_x + 5 * grid, start_y - 5 * grid
    R_major = 3 * grid # 外接圆半径3格 (120)
    draw_star(cx, cy, R_major, "yellow")
    
    # 3. 绘制四个小五角星 (中心点按标准网格，半径1格，且各有一个角对准大星中心)
    R_minor = 1 * grid # 小星外接圆半径1格 (40)
    
    # 小星1：上2格，左10格
    draw_star(start_x + 10 * grid, start_y - 2 * grid, R_minor, "yellow", cx, cy)
    # 小星2：上4格，左12格
    draw_star(start_x + 12 * grid, start_y - 4 * grid, R_minor, "yellow", cx, cy)
    # 小星3：上7格，左12格
    draw_star(start_x + 12 * grid, start_y - 7 * grid, R_minor, "yellow", cx, cy)
    # 小星4：上9格，左10格
    draw_star(start_x + 10 * grid, start_y - 9 * grid, R_minor, "yellow", cx, cy)

    turtle.update()
    print("绘制完成！【请勿关闭画图窗口】，直接在控制台按回车键继续...")
    input()

def task2_snowflake():
    """任务二：绘制随机雪花"""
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
    """任务三：判断输入年份是否为闰年"""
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