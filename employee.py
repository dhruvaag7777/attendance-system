from datetime import datetime

C = []

while True:
    print("1.Login/Logout")
    print("2.Exit")
    ch = int(input())
    
    if ch == 1:
        empno = input('Employ number = ')
        
        if empno in C:
            status = "out"
            C.remove(empno)
        else:
            status = "in"
            C.append(empno)

        fp = open("logs.txt", "a")
        fp.write(f"{empno},{datetime.now()},{status}\n")
        fp.close()

    elif ch == 2:
        if len(C) == 0:
            break
        else:
            print("Someone still working !!")