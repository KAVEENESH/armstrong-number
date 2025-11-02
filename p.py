a=int(input("number"))
if a<10:
    print("amstrong number",a)
else:
    c=len(str(a))
    for b in range(1,int(sum(str(a))**c)):
        if b==a:
            print("armstrong no.")
        else:
            print("not armstrong no.")