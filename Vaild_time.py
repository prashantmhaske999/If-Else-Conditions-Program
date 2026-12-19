hour=int(input("Enter Hour: ")) 
minute=int(input("Enter Minute: "))
second=int(input("Enter Second: "))

if hour>0 and hour<24 and minute>=0 and minute<60 and second>=0 and second<60:
    print(hour,":",minute,":",second,"is a valid time.")
else:
    print(hour,":",minute,":",second,"is not a valid time.") 