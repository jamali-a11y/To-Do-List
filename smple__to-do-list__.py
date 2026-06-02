list=[]
i=1
print("TO____DO___LIST".center(50))
k=["A.TO add a task          B.Remove a task\nC.View the tasks          D.Exist:"]
while True :
    for kn in k:
     x=input(kn)
    
    match x:
        case "a":
            list.append(input("Enter a task :"))
        case "b":
            list.remove(input("What you want to remove:"))
        case "c":
            for a in list:
                print("Task",i,":",a)
                
                i+=1
                
            
        case "d":
            break