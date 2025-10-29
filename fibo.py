def fibo(n):
    
    a = 0;
    b = 1
    print(f"{a} {b}", end=" ")
    for i in range(3, n+1):
        fibo = a+b
        a = b
        b = fibo
        
        print(fibo, end = " ");
        

n = int(input("Enter a number: "))
print("Here is the fibonacci series: ", end=" ")
fibo(n)


    