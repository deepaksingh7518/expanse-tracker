# Expanse Tracker Prject
espense = []
print("welcome to Expense Tracker : less expanse")
while True:
    print("===MENU===")
    print("1, Add Expanse")
    print("2, view all Expanse")
    print("3, View Total Expanse")
    print("4,exits")

    choice= int(input("Please Enter the Choise:"))

    if(choice ==1):
        Date= input("Enter the Date of Expense?")
        category= input("which type of expanse: food, travel, books")
        discription=input("enter more detail ")
        amount= float(inpuut("enter the amount"))
        
        expanse={
            "date":date,
            "category":category,
            "description":description,
            "amount":amount
        }

        expanses.append(expanse)
        print("\n expanse added succesfully")

    if(choice==2):
        if(len(expanse)==0 ):
            print("no expanse added")
        else:
            print("total espanse====")
            count=1
            for each expanse:
                print(f"kharcha number{count}->{eachkharcha["date"]},{eachkharcha["cataegory"]},{eachkharcha["description"]},{eachkharcha["amount"]} ")
                count=count+1

    if(choice==3):
        total=0
        for eachkharcha in expanselist:
            total=total+eachkharcha["amount"]
        print("\n total kharcha",total)                        
    elif(choice):
        print(("thanks you for our system"))
        break
    else:
        print("invalid choice. try again")


