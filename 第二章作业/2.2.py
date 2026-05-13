a = int(input('请输入年份'))
b = int(input('请输入月份'))
if b == 1:
    print(f'{a}年{b}月有31天')
elif b == 3:
    print(f'{a}年{b}月有31天')
elif b == 5:
    print(f'{a}年{b}月有31天')
elif b == 7:
    print(f'{a}年{b}月有31天')
elif b == 8:
    print(f'{a}年{b}月有31天')
elif b == 10:
    print(f'{a}年{b}月有31天')
elif b == 12:
    print(f'{a}年{b}月有31天')
elif b == 4:
    print(f'{a}年{b}月有30天')
elif b == 6:
    print(f'{a}年{b}月有30天')
elif b == 9:
    print(f'{a}年{b}月有30天')
elif b == 11:
    print(f'{a}年{b}月有30天')
elif b == 2:
    if a % 4 == 0 and a % 100 != 0:
        print(f'{a}年{b}月有28天')
    elif a % 400 == 0:
        print(f'{a}年{b}月有28天')
    else:
        print(f'{a}年{b}月有29天')