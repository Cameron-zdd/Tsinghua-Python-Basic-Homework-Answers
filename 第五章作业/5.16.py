import random
from itertools import permutations, product

def calculate_24(numbers):
    """判断给定的4个数字能否通过四则运算得到24，并返回计算公式"""
    operators = ['+', '-', '*', '/']
    
    # 生成所有数字的排列
    for nums in permutations(numbers):
        # 生成所有操作符的排列
        for ops in product(operators, repeat=3):
            # 构造所有可能的括号组合
            expressions = [
                f"({nums[0]} {ops[0]} {nums[1]}) {ops[1]} ({nums[2]} {ops[2]} {nums[3]})",
                f"(({nums[0]} {ops[0]} {nums[1]}) {ops[1]} {nums[2]}) {ops[2]} {nums[3]}",
                f"({nums[0]} {ops[0]} ({nums[1]} {ops[1]} {nums[2]})) {ops[2]} {nums[3]}",
                f"{nums[0]} {ops[0]} (({nums[1]} {ops[1]} {nums[2]}) {ops[2]} {nums[3]})",
                f"{nums[0]} {ops[0]} ({nums[1]} {ops[1]} ({nums[2]} {ops[2]} {nums[3]}))"
            ]
            # 逐一计算表达式的值
            for expr in expressions:
                try:
                    if abs(eval(expr) - 24) < 1e-6:  # 判断是否等于24（考虑浮点数误差）
                        return True, expr
                except ZeroDivisionError:
                    continue
    return False, None

def validate_user_expression(expression, numbers):
    """验证用户输入的表达式是否正确"""
    try:
        # 检查表达式是否只使用了给定的数字
        used_numbers = [int(num) for num in expression if num.isdigit()]
        if sorted(used_numbers) != sorted(numbers):
            return False
        # 检查表达式是否等于24
        return abs(eval(expression) - 24) < 1e-6
    except Exception:
        return False

# 主程序
if __name__ == "__main__":
    rounds = 10  # 每轮10局
    correct_count = 0  # 用户答对的次数

    for i in range(1, rounds + 1):
        # 随机生成4个[1, 13]之间的整数
        numbers = [random.randint(1, 13) for _ in range(4)]
        print(f"第 {i} 局: 随机生成的数字为 {numbers}")

        # 判断是否可以算出24
        can_calculate, formula = calculate_24(numbers)
        if not can_calculate:
            print("这组数字无法算出24，跳过本局。")
            continue

        # 接受用户输入
        user_expression = input("请输入一个计算表达式（使结果为24）：")
        if validate_user_expression(user_expression, numbers):
            print("正确！")
            correct_count += 1
        else:
            print(f"错误！正确答案示例: {formula}")

    # 统计胜率
    print(f"\n游戏结束！您在本轮的胜率为: {correct_count / rounds * 100:.2f}%")