base=int(input("enter the base :"))
exponent=int(input("enter the exponent(non negative): "))

result=1
for i in range(exponent):
    result=result*base

    print(f"{base} ^ {exponent} ^ ={result}")