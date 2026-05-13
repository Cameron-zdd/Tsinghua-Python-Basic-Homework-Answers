captial0 = float(input('请输入一年期定期存款本金'))
rate = float(input('请输入一年期定期存款利率'))
captial1 = captial0 * (1+rate/100)
judgment = input('到期自动转存 是/否？')
if judgment == '是':
    captial2 = captial1 * (1+rate/100)
    captial3 = captial2 * (1+rate/100)
    print(f'转存一次后本金和利息总额为{captial2}')
    print(f'转存两次后本金和利息总额为{captial3}')
else:
    print(f"一年1期满后本金和利息总额为{captial1}")