def is_valid_python_identifier(identifier):
    """
    判断输入的字符串是否为合法的 Python 标识符。

    参数:
        identifier (str): 用户输入的字符串。

    返回:
        bool: 如果是合法的 Python 标识符，返回 True；否则返回 False。
    """
    if not identifier:
        return False
    return identifier.isidentifier()

# 测试函数
if __name__ == "__main__":
    user_input = input("请输入一个字符串：")
    if is_valid_python_identifier(user_input):
        print(f"'{user_input}' 是一个合法的 Python 标识符。")
    else:
        print(f"'{user_input}' 不是一个合法的 Python 标识符。")