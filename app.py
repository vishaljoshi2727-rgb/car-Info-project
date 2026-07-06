cars=["audi","BMW","mercedes"]
print("Car Brands:")
for car in cars:
  print(car)

Brand=input("enter the brand name ")
if Brand=="audi":
    print("you have selected",Brand)
    
    range_of_Budget=int(input("enter the maximum range of Budget :"))
    
    audi_categories={"luxury cars":["audi-Q3","audi-A4","audi-A6","audi-Q7"],
                     "sports cars":["audi-S5","audi-Q8"]}
  
    for key in audi_categories:
        print(key)  
  
    category=input("please enter the category from above :")
    
    if range_of_Budget<4300000:
        print("Sorry,there is no any car available in range of your Budget")
  
    if category=="luxury cars":
        
            if range_of_Budget>=4300000 and range_of_Budget<=5300000:
                print(audi_categories['luxury cars'][0],"is available in your Budget")

            if range_of_Budget>=4600000 and range_of_Budget<=5600000:
                print(audi_categories["luxury cars"][1],"is available in your Budget")

            elif range_of_Budget>=6400000 and range_of_Budget<=7000000:
                print(audi_categories["luxury cars"][2],"is available in your Budget")

            elif range_of_Budget>=8600000:
                print(audi_categories["luxury cars"][3],"is available in your Budget")
            else:
                print("There is no any luxury car available in range of your budget")
        
    elif category=="sports cars":
        if range_of_Budget>=7300000: #and range_of_Budget<=8000000
            print(audi_categories["sports cars"][0],"is available in your Budget")
        elif range_of_Budget>=17800000:
            print(audi_categories["sports cars"][1],"is available in your Budget")
        else:
            print("There is no any sports car available in range of your budget")
    
elif Brand=="BMW":
    
    print("you have selected",Brand)
    range_of_Budget=int(input("enter the maximum range of Budget :"))
  
    BMW_categories={"luxury cars":["BMW-2","BMW-3","BMW-5","BMW-7"],
                   "sports cars":["BMW-Z4","BMW-M2","BMW-M4"]}
  
    for key in BMW_categories:
        print(key)  
  
    category=input("please enter the category from above :")
  
   
    if range_of_Budget<4580000:
        print("Sorry,there is no any car available in range of your Budget")
  
    if category=="luxury cars":
         
       
            if range_of_Budget>=4580000 and range_of_Budget<=4770000:
                print(BMW_categories['luxury cars'][0],"is available in your Budget")

            elif range_of_Budget>=7280000 and range_of_Budget<=7540000:
                print(BMW_categories["luxury cars"][1],"is available in your Budget")

            elif range_of_Budget>=7480000 and range_of_Budget<=7480000:
                print(BMW_categories["luxury cars"][2],"is available in your Budget")

            elif range_of_Budget>=18300000:
                print(BMW_categories["luxury cars"][3],"is available in your Budget")
            else:
                print("There is no any luxury car available in range of your budget")

    elif category=="sports cars":
            if range_of_Budget>=9050000 and range_of_Budget<=9520000:
                print(BMW_categories["sports cars"][0],"is available in your Budget")

            elif range_of_Budget>=10200000 and range_of_Budget<=16600000:
                print(BMW_categories["sports cars"][1],"is available in your Budget")

            elif range_of_Budget>=15500000:
                print(BMW_categories["sports cars"][2],"is available in your Budget")
            else:
                print("There is no any sports car available in range of your budget")

elif Brand=="mercedes":
    print("you have selected",Brand)
    
    range_of_Budget=int(input("enter the maximum range of Budget :"))
  
    mercedes_categories={"luxury cars":["Mercedes-Benz A-Class Limousine","Mercedes-Benz C-Class","Mercedes-Benz E-Class","Mercedes-Benz GLE"],
                         "sports cars":["Mercedes-AMG C43","Mercedes-AMG SL","Mercedes-AMG S63"]}
  
    for key in mercedes_categories:
        print(key)  
  
    category=input("please enter the category from above :")
  
   
    if range_of_Budget<4480000:
        print("Sorry,there is no any car available in range of your Budget")
  
    if category=="luxury cars":
         
       
            if range_of_Budget>=4480000 and range_of_Budget<=4600000:
                print(mercedes_categories['luxury cars'][0],"is available in your Budget")

            elif range_of_Budget>=5880000 and range_of_Budget<=6400000:
                print(mercedes_categories["luxury cars"][1],"is available in your Budget")

            elif range_of_Budget>=7800000 and range_of_Budget<=9200000:
                print(mercedes_categories["luxury cars"][2],"is available in your Budget")

            elif range_of_Budget>=9600000 and range_of_Budget<=11200000:
                print(mercedes_categories["luxury cars"][3],"is available in your Budget")
            else:
                print("There is no any luxury car available in range of your budget")
   
    elif category=="sports cars":
        
            if range_of_Budget>=9400000: #and range_of_Budget<=9520000
                print(mercedes_categories["sports cars"][0],"is available in your Budget")

            elif range_of_Budget>=23400000: #and range_of_Budget<=16600000
                print(mercedes_categories["sports cars"][1],"is available in your Budget")

            elif range_of_Budget>=32000000 and range_of_Budget<=38000000:
                print(mercedes_categories["sports cars"][2],"is available in your Budget")
            else:
                print("There is no any sports car available in range of your budget")