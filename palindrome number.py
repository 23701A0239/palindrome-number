def reverse(n):
    out=0
    store=n
    while n>0: 
        rem=n%10
        out=out*10+rem
        n=n//10
    if store==out:
        return("palindrome number")
    else:
        return("not a palidrome number")

n=int(input("Enter the number:"))
p=reverse(n)
print(p)
