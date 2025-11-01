def getMult(x,y):
    if x < y:
        print("Multiples of 3 between",x,"and",y,":")
        for num in range(x + 1, y):
            if num%3 == 0:
                print(num)
    else:
        print("Error: x should be less than y")

x = int(input("Enter the first number: "))
y = int(input("Enter the second number: "))

getMult(x,y)