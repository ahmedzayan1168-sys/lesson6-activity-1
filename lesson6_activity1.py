# smart school day planner
print("answer 3 questions and i will plan your day \n ")
day = input("what day is today (monday-sunday)- ")
weather = input("how is the weather today (sunny / rainy / cloudy )- ")
homework = input("is your homework done (yes/no)- ")
print(f"your plan for the {day} ")

if day in ("saturday" , "sunday") :
    print("its weekend enjoy ")

elif day == "monday" or day == "wednesday" or day == "tuesday" :
    print("its regular school days, focus ")  

else :
    print ("play football ")   

if weather == "sunny" and homework == "yes" :
    print("weather is great , homework is done go to the park" )

elif weather == "sunny"  and not (homework  == "yes") :
    print("weather is sunny , homework is not done ,compelete the homework")

else :              
    print("weather is good , no homework is done")   
    

