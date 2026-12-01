
Dollar = 100
HalfDollar = Dollar/2
Quarter = 25
Dime = 10
Nickle = 5
Peny = 1

# [Dollar, HalfDollar, Quarter, Dime, Nickle, Peny]

def f(s,c):
    # c is the price in cents
    # s is the type of change, 1: most change, 2: least change
    # needs to return the exact change in tender
    if (s == 1):
        return [0, 0, 0, 0, 0, c]
    elif (s==2):
        for i in [100, 50, 25, 10, 5, 1]:
            if (i>c):
                # go to the next
            else:
                # i<=c
                # c/i is the amount of the tender i used
                c = c - (i * (c/i))
    else:
        return []
