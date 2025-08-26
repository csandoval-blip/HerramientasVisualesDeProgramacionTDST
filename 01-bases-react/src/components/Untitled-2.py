def factoria(n):
    fact = 1
    for x in range(1,n+1,1):
       fact = fact *x
    print ("Factorial de",n,"es: ", fact)
factoria(5)