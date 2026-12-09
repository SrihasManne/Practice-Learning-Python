num = int (input ("Enter a number: "))
if num > 0:
    if num <= 10:
        if num % 2 == 0:
            print ("Small Positive Even Number")
        else:
            print ("Small Positive Odd Number")
    elif 10 < num < 100:
        if num % 2 == 0:
            print ("Medium Positive Even Number")
        else:
            print ("Medium Positive Odd Number")
    elif num >= 100:
        if num % 2 == 0:
            print ("Large Positive Even Number")
        else:
            print ("Large Positive Odd Number")
elif num < 0:
    if num % 2 == 0:
        print ("Negative Even Number")
    else:
        print ("Negative Odd Number")
else:
    print ("The number is zero")

