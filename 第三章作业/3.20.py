min_value = 1
max_value = 100
# 获取用户输入的整数
prompt = input(f"请输入一个范围在{min_value}到{max_value}之间的整数: ") 
try:
    n = int(prompt)
    if n < min_value or n > max_value:
        raise ValueError(f"输入的整数必须在{min_value}到{max_value}之间。")
except ValueError as e:
    print(f"无效输入: {e}")
