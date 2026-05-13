a = int(input('请输入年份'))
b = int(input('请输入月份'))
c = int(input('请输入日期'))
d = [0,31,29,31,30,31,30,31,31,30,31,30,31]
e = [0,31,28,31,30,31,30,31,31,30,31,30,31]
outcome = 0
if b == 1:
    print(f'该日为该年的第{c}天')
elif a % 4 == 0 and a % 100 != 0:
    for i in range(1,b):
        outcome = outcome + d[i]
        final = outcome + c
    print(f'该日为这一年的第{final}天')
elif a % 400 == 0:
    for i in range(1,b):
        outcome = outcome + d[i]
        final = outcome + c
    print(f'该日为这一年的第{final}天')
else:
    for i in range(1,b):
        outcome = outcome + e[i]
        final = outcome + c
    print(f'该日为这一年的第{final}天')