def evaluate_expression(expression):
    def precedence(op):
        """返回运算符的优先级"""
        if op in ('+', '-'):
            return 1
        if op in ('*', '/'):
            return 2
        return 0

    def apply_operator(operators, values):
        """从栈中取出操作符和操作数并计算结果"""
        right = values.pop()
        left = values.pop()
        op = operators.pop()
        if op == '+':
            values.append(left + right)
        elif op == '-':
            values.append(left - right)
        elif op == '*':
            values.append(left * right)
        elif op == '/':
            values.append(left / right)

    def is_digit_or_dot(c):
        """判断字符是否为数字或小数点"""
        return c.isdigit() or c == '.'

    # 栈用于存储操作数和操作符
    values = []
    operators = []
    i = 0
    while i < len(expression):
        if expression[i] == ' ':
            # 跳过空格
            i += 1
            continue
        elif expression[i] == '(':
            # 左括号直接入操作符栈
            operators.append(expression[i])
        elif expression[i] == ')':
            # 遇到右括号，计算括号内的表达式
            while operators and operators[-1] != '(':
                apply_operator(operators, values)
            operators.pop()  # 弹出左括号
        elif is_digit_or_dot(expression[i]):
            # 处理数字（包括多位数和小数）
            num = []
            while i < len(expression) and is_digit_or_dot(expression[i]):
                num.append(expression[i])
                i += 1
            values.append(float(''.join(num)))
            continue  # 防止多读一位
        else:
            # 遇到操作符
            while (operators and operators[-1] != '(' and
                   precedence(operators[-1]) >= precedence(expression[i])):
                apply_operator(operators, values)
            operators.append(expression[i])
        i += 1

    # 处理剩余的操作符
    while operators:
        apply_operator(operators, values)

    return values[0]

# 主程序
if __name__ == "__main__":
    expression = input("请输入一个算术表达式：")
    try:
        result = evaluate_expression(expression)
        print(f"结果: {result}")
    except Exception as e:
        print(f"表达式无效: {e}")