captial0 = float(input('请输入一年期定期存款本金'))
rate = float(input('请输入一年期定期存款利率'))
captial1 = captial0 * (1+rate/100)
print(f"一年1期满后本金和利息总额为{captial1}")