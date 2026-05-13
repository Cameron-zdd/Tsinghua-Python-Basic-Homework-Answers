element = ['a','e','i','o','u']
s = list(input('请输入一个字符串'))
l = len(s)
t = 0
for m in element:
    for n in s:
        if m == n:
            t += 1
        else:
            t += 0
r = t/l
print(f'出现总次数为{t}')
print(f'出现总频率为{r}')
        
