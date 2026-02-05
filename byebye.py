valid=False
while not valid:
    try:
        n=int(input("PLease enter a number: "))
        #enter an even number
        while n%2==0:

            print("bye")
        valid=True
    except ValueError:
        print("Invalid")