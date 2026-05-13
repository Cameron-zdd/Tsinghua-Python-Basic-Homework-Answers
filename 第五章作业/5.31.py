import math

# 定义三角函数字典
functions = {
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan
}

# 主程序
if __name__ == "__main__":
    print("可用的函数名称：sin, cos, tan")
    func_name = input("请输入函数名称：")
    try:
        if func_name in functions:
            x = float(input("请输入自变量 x 的值（单位：弧度）："))
            result = functions[func_name](x)
            print(f"{func_name}({x}) = {result}")
        else:
            print("无效的函数名称！")
    except Exception as e:
        print(f"发生错误：{e}")