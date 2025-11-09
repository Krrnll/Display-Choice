# Kris Rainiell D. Basco
# November 10, 2025
# This program lets the user choose what to display between A, B, and C. 

print("> > > > > Display Menu < < < < <")
while True:
    print("\nChoose the letter of desired display:")
    print("1. Display [A]")
    print("2. Display [B]")
    print("3. Display [C]")
    print("4. Exit [X]") 
    
    # Inputs
    choice = input("\nEnter your Choice: ").upper() 
    
    if choice == 'A':
        print("*\n* *\n* * *\n* * * *\n* * * * *\n* * * *\n* * *\n* *\n*") 
    elif choice == 'B':
        print("        *\n      * *\n    * * *\n  * * * *\n* * * * *\n  * * * *\n    * * *\n      * *\n        *")
    elif choice == 'C':
        print("*               *\n* *           * *\n* * *       * * *\n* * * *   * * * *\n* * * * * * * * *\n* * * *   * * * *\n* * *       * * *\n* *           * *\n*               *")
    elif choice == 'X':
        print("Exiting the progrgam. Thank you!")
        break
    else:
        print("Invalid input. Please reselect.")