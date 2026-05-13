n = int(input('请输入一个合数'))
def prime_factors(n):
    factors = []
    divisor = 2
    
    while n > 1:
        while n % divisor == 0:
            factors.append(divisor)
            n = n // divisor
        divisor += 1
    
    return factors

factors = prime_factors(n)
expression = ' * '.join(map(str, factors))
print(f"{n} = {expression}") 