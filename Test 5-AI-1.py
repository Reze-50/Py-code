import turtle
import math
import random

# ==================== 任务一：绘制五星红旗 ====================
def draw_star(cx, cy, r, color, ref_x=None, ref_y=None):
    """绘制五角星的辅助函数"""
    turtle.penup()
    turtle.goto(cx, cy)
    
    # 如果提供了参考点，则计算指向参考点的角度（用于倾斜的小五角星）
    if ref_x is not None and ref_y is not None:
        angle = math.degrees(math.atan2(ref_y - cy, ref_x - cx))
    else:
        # 大五角星默认向上
        angle = 90

    # 计算五角星的5个顶点坐标
    pts = []
    for i in range(5):
        rad = math.radians(angle - i * 144)
        x = cx + r * math.cos(rad)
        y = cy + r * math.sin(rad)
        pts.append((x, y))

    # 按照 0-2-4-1-3 的顺序连接顶点绘制五角星
    order = [0, 2, 4, 1, 3]
    turtle.goto(pts[order[0]][0], pts[order[0]][1])
    turtle.pendown()
    turtle.color(color)
    turtle.begin_fill()
    for idx in order[1:]:
        turtle.goto(pts[idx][0], pts[idx][1])
    turtle.goto(pts[order[0]][0], pts[order[0]][1]) # 闭合图形
    turtle.end_fill()
    turtle.penup()

def task1_flag():
    """任务一：绘制五星红旗"""
    print("\n--- 开始绘制五星红旗 ---")
    turtle.reset()
    turtle.speed(0) # 设置最快绘制速度
    turtle.hideturtle()

    # 设定画布基准：假设左上角为(-150, 100)，网格大小为20，宽15格，高10格
    # 1. 绘制红色矩形背景 (宽300, 高200)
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

    # 2. 绘制大五角星 (中心在(5,5)，转换为坐标即(-50, 0)，半径60)
    draw_star(-50, 0, 60, "yellow")

    # 3. 绘制四个小五角星 (中心坐标根据标准比例换算，半径20，均指向大星中心)
    ref_x, ref_y = -50, 0
    # 小星1：中心(10, 2) -> (50, 60)
    draw_star(50, 60, 20, "yellow", ref_x, ref_y)
    # 小星2：中心(12, 4) -> (90, 20)
    draw_star(90, 20, 20, "yellow", ref_x, ref_y)
    # 小星3：中心(12, 7) -> (90, -40)
    draw_star(90, -40, 20, "yellow", ref_x, ref_y)
    # 小星4：中心(10, 9) -> (50, -80)
    draw_star(50, -80, 20, "yellow", ref_x, ref_y)

    print("五星红旗绘制完成！请在画布中查看，按回车键继续下一个任务...")
    input() # 暂停，等待用户查看


# ==================== 任务二：绘制随机雪花 ====================
def task2_snowflake():
    """任务二：绘制随机雪花"""
    print("\n--- 开始绘制随机雪花 ---")
    turtle.reset()
    turtle.speed(0)
    turtle.bgcolor("black") # 设置黑色背景
    turtle.colormode(255)
    turtle.hideturtle()

    # 1. 绘制地上积雪（随机位置的横向线段）
    for _ in range(80):
        turtle.penup()
        x = random.randint(-400, 400)
        y = random.randint(-300, -100)
        turtle.goto(x, y)
        turtle.pendown()
        # 随机选择积雪颜色和粗细
        turtle.color(random.choice(["white", "gray", "lightgray"]))
        turtle.pensize(random.choice([2, 3, 4]))
        turtle.forward(random.randint(20, 80))

    # 2. 绘制空中的彩色雪花
    colors = ["red", "green", "blue", "yellow", "purple", "cyan", "orange", "pink", "white"]
    for _ in range(60):
        turtle.penup()
        x = random.randint(-400, 400)
        y = random.randint(-100, 300)
        turtle.goto(x, y)
        turtle.pendown()
        
        turtle.color(random.choice(colors))
        turtle.pensize(2)
        size = random.randint(5, 20) # 随机雪花大小
        
        # 采用八条线交叉的图案绘制雪花
        for _ in range(8):
            turtle.forward(size)
            turtle.backward(size)
            turtle.right(45)

    print("随机雪花绘制完成！请在画布中查看，按回车键继续下一个任务...")
    input()
    turtle.bgcolor("white") # 恢复默认背景色


# ==================== 任务三：闰年判断 ====================
def task3_leap_year():
    """任务三：判断输入年份是否为闰年 (使用if-elif-else)"""
    print("\n--- 开始判断闰年 ---")
    year_input = input("请输入一个年份: ")
    
    # 数据合法性校验
    if not year_input.isdigit():
        print("输入无效！请输入正确的正整数年份。")
        return
        
    year = int(year_input)
    
    # 利用多分支选择结构（if-elif-else）进行闰年判断
    # 规则：能被400整除，或者能被4整除但不能被100整除的年份是闰年
    if year % 400 == 0:
        print(f"{year}是闰年")
    elif year % 100 == 0:
        print(f"{year}不是闰年")
    elif year % 4 == 0:
        print(f"{year}是闰年")
    else:
        print(f"{year}不是闰年")


# ==================== 主函数 ====================
def main():
    """主函数：按顺序调用三个任务"""
    task1_flag()
    task2_snowflake()
    task3_leap_year()
    print("\n所有任务执行完毕！")

if __name__ == "__main__":
    main()