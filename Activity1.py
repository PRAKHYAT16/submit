print("----------ATM dispensor machine--------- ")
total_100=total_50=total_20=total_10=total_5=total_1=0
coustmer_served=0
total_dispensing=0

serving = True
while serving:
    name = input("Enter coustmer name")
    amount = int(input(f"Hello {name}! enter withdrawal amount:   "))
    if amount <= 0:
        print("Invalid Amount, Please enter a positive number")
        continue
    print(f"\nDispensing {amount} units for {name}")
    remaining = amount
    idx = 1 
    while idx <=6:
        if idx==1: value=100
        if idx==2: value=50
        if idx==3: value=20
        if idx==4: value=10
        if idx==5: value=1
        count = remaining//value
        if count >0:
            print(f"  {count} x {value}=unit note(s) = {count * value}")
            remaining-= count*value
            if value== 100: total_100 += count
            elif value == 50: total_50 += count
            elif value == 20: total_20 += count
            elif value == 10: total_10 += count
            elif value == 5: total_5 += count
            else: total_1 += count
        
        idx+= 1
    coustmer_served += 1
    total_dispensing += amount
    print("Tramsaction complete" )
    again = input("Next coustmer (y/n):  ")
    if again !="y":
        serving=False
print("\n-----DAILY DENOMINATION REPORT-----")
for slot in range(1,7):
    if slot == 1: value, total = 100, total_100
    elif slot == 2: value, total = 50, total_50
    elif slot == 3: value, total = 20, total_20
    elif slot == 4: value, total = 10, total_10
    elif slot == 5: value, total = 5, total_5
    else: value, total = 1, total_1
    if total>0:
        print(f"   {value}-unit notes dispensed : {total}", end="")
        for note in range(total):
            print("=" , end="")
        print()
print(f"\nCoustmer served :{coustmer_served}")
print(f"Total dispensed: {total_dispensing}units")