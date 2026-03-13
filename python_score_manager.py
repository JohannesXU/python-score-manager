from pathlib import Path
file=Path("scores.txt")

scores={}
if file.exists():
    for line in file.read_text().splitlines():
        name,score=line.split()
        score=int(score)
        
        if name not in scores:
            scores[name]=[]
        scores[name].append(score)
        
while True:
    print("\nOptions:")
    print("1-Add score")
    print("2-Show averages")
    print("3-Show all scores")
    print("q-Quit")
    
    choice=input("Choose: ")
    
    if choice=="1":
        name=input("Student name: ")
        score=int(input("Score: "))
        
        if name not in scores:
            scores[name]=[]
            
        scores[name].append(score)
    
    elif choice=="2":
        print("\nAverage scores:")
        for name, values in scores.items():
            avg=sum(values)/len(values)
            print(f"{name}: {avg:.1f}")
            
    elif choice=="3":
        print("\nAll scores:")
        for name, values in scores.items():
            print(f"{name}: {values}")
            
    elif choice=="q":
        break
    else:
        print("Invalid choice.")
    
 
lines=[]
for name, values in scores.items():
    for score in values:
        lines.append(f"{name} {score}")
        