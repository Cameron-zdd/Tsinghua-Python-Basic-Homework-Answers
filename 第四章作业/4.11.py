import random

def calculate_pi(num_points):
    """
    使用蒙特卡罗方法计算圆周率。
    
    参数:
        num_points (int): 随机生成的点的数量。
        
    返回:
        float: 计算得到的圆周率。
    """
    inside_circle = 0

    for _ in range(num_points):
        # 随机生成点 (x, y)，范围在 [0, 1] 内
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        
        # 判断点是否在四分之一圆内
        if x**2 + y**2 <= 1:
            inside_circle += 1

    # 四分之一圆的面积比例为 inside_circle / num_points
    # 圆周率 π = 4 * (四分之一圆的面积比例)
    pi_estimate = 4 * (inside_circle / num_points)
    return pi_estimate

def main():
    # 用户输入随机点的数量
    num_points = int(input("请输入随机生成的点的数量："))
    pi = calculate_pi(num_points)
    print(f"使用 {num_points} 个点计算得到的圆周率为：{pi}")

if __name__ == "__main__":
    main()

