a = int(input('请输入第一个整数'))
b = int(input('请输入第二个整数'))
outcome1 = 1
outcome2 = 1
for i in range (1,a+1):
    outcome1 = outcome1 * i
for i in range (1,b+1):
    outcome2 = outcome2 * i
c = outcome1 + outcome2
print(f'两个整数的阶乘之和为{c}')
