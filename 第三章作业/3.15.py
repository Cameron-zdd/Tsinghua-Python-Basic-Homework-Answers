def is_prime(num):
    """判断一个数是否为素数"""
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def get_prime_gap(n):
    """返回n后素数与前素数的差值"""
    if is_prime(n):
        return 0

    # 找前一个素数
    prev_prime = n - 1
    while prev_prime > 1 and not is_prime(prev_prime):
        prev_prime -= 1

    # 找后一个素数
    next_prime = n + 1
    while not is_prime(next_prime):
        next_prime += 1

    return next_prime - prev_prime

# 测试
if __name__ == "__main__":
    n = int(input("请输入一个整数: "))
    gap = get_prime_gap(n)
    print(f"{n}的前后素数差值为: {gap}")