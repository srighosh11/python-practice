#calculator : 

def calculator(a,b,op):
    if op=='+':
        return a+b
    if op== '- ':
        return a-b
    if op=='* ':
        return a*b
        
    if op=='/' :
        return a/b
        
        
a,b=map(int,input("enter the value: ").split())
#b=int(input("enter the value:")) 
op=input("enter tge operator: ")  
print(calculator (a,b,op))

