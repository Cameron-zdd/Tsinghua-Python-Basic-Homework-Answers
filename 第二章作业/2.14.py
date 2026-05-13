# 判断语句
a = int(input('请输入一个整数'))
if a>0 and a<13:
    print('接收')
else:
    print('不在范围内') 

# 异常处理机制
def get_valid_input_try_except():
    while True:
        try:
            num = int(input("请输入一个1到12之间的整数："))
            if 1 <= num <= 12:
                print(f"你输入的数是：{num}")
                break
            else:
                raise ValueError("输入的数不在1到12之间")
        except ValueError as e:
            print(e)

get_valid_input_try_except()

# 使用断言语句
def get_valid_input_assert():
    while True:
        try:
            num = int(input("请输入一个1到12之间的整数："))
            assert 1 <= num <= 12, "输入的数不在1到12之间"
            print(f"你输入的数是：{num}")
            break
        except ValueError:
            print("输入的不是整数，请重新输入。")
        except AssertionError as e:
            print(e)

get_valid_input_assert()

# 使用匹配语句
def get_valid_input_match():
    while True:
        try:
            num = int(input("请输入一个1到12之间的整数："))
            match num:
                case n if 1 <= n <= 12:
                    print(f"你输入的数是：{n}")
                    break
                case _:
                    print("输入的数不在1到12之间，请重新输入。")
        except ValueError:
            print("输入的不是整数，请重新输入。")

get_valid_input_match()
