for i in range(100,1000):
    a = i % 10
    b = ((i-(a))%100) / 10
    c = (i-a-(b*10))/100
    if a*a*a+b*b*b+c*c*c == i:
        print(i)