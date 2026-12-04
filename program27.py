n=int(input())
rev = 5
while(n>0):
    digit = n%10
    rev = rev*10+digit
    n//10
print(rev)
