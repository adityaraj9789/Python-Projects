def coffee():
    print("\n\t-------Coffee Recipee-------")
    
    print("step 1:- Boil The Milk")
    b=input("if done step 1 enter yes:")
    print("Step 2:-after boiling milk add coffe sachet o it")
    d=input("if done type yes")
    print("step 3:-Add required sugar and stire till good mix")
    return
def tea():
    print("\n\t------Tea Recipe-------")
    print("step 1:- take water Into a vessel and boil it with tea leaves")
    b=input("If done type yes:")
    print("step2:- let the water boil after the it some ginger as per your taste")
    c=input("If done type yes:")
    print("step3:-after adding the milk let it heat up on low flame till it gets boil \nNow after boil your tea is done........")
    return
print("\n------------------RECIPE BOOK----------------------")
order=input("""Enter the Recipe you want to know
        1)Coffee Recipe
        2)Tea Recipe
        ::::::::::::""")
if order=="Coffee Recipe":
    a=coffee()
elif order=="Tea Recipe":
    b=tea()
else:
    print("No command recevied\n program terminated")

