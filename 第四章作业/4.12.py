import pickle
import random

def main():
    # 打开文件以写入二进制数据
    with open("floats_dump_file.dat", "wb") as file:
        for _ in range(10):
            # 随机生成一个 [0.0, 1.0] 之间的浮点数
            num = random.uniform(0.0, 1.0)
            # 使用 pickle 将浮点数写入文件
            pickle.dump(num, file)

    print("随机生成的浮点数已写入文件。")

    # 打开文件以读取二进制数据
    with open("floats_dump_file.dat", "rb") as file:
        print("从文件中读取的浮点数：")
        for _ in range(10):
            # 使用 pickle 从文件中读取浮点数
            num = pickle.load(file)
            print(num)

if __name__ == "__main__":
    main()