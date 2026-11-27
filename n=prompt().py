def sieve(pn):
    prime = [True for i in range(pn+1)]
    p = 2
    while(p*p<=pn):
        if prime[p]==True:
            for j in range(p*p,pn+1,p):
                prime[j]=False
        p+=1
    for p in range(2,pn+1):
        if prime[p]==True:
            print(p)
n = int(input("Enter a number"))
sieve(n)
    