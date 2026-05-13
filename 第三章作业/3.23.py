from prime_utils import is_prime  # 导入 is_prime 函数

def test_prime():
    """接受用户输入并判断是否为素数"""
    try:
        n = int(input("请输入一个自然数: "))
        if n < 0:
            raise ValueError("输入必须是非负整数")
        if is_prime(n):
            print(f"{n} 是一个素数。")
        else:
            print(f"{n} 不是一个素数。")
    except ValueError as e:
        print(f"输入错误: {e}")

# 测试
if __name__ == "__main__":
    test_prime()