# i want make one funny game
first_number = 1
while first_number<100 :
    if first_number%2==0 :
        print(f"{first_number}_dop")
    elif first_number%3==0 :
        print(f"{first_number}_sop")
    elif first_number%5==0 :
        print(f"{first_number}_pap")
    else:
        print(first_number)
    first_number+=1
