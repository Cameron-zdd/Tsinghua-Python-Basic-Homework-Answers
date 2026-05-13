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

# 主程序
if __name__ == "__main__":
    # 随机生成4个[1, 13]之间的整数
    numbers = [random.randint(1, 13) for _ in range(4)]
    print(f"随机生成的数字为: {numbers}")
    
    # 判断是否可以算出24
    can_calculate, formula = calculate_24(numbers)
    if can_calculate:
        print(f"可以算出24，计算公式为: {formula}")
    else:
        print("无法算出24。")