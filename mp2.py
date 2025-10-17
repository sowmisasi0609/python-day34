while True:
    rows = int(input("Enter the number of rows (negative number to stop): "))
    if rows < 0:
        print("Program stopped.")
        break
    print("\nNumber Pyramid:")
    for i in range(1, rows + 1):
    
        print(" " * (rows - i), end="")
    
        for j in range(1, i + 1):
            print(j, end=" ")
        print() 
    print()  
