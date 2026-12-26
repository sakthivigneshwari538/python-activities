marks = []

def details():

    j = 1
    name = input("Enter student's name: ")

    for mark in range(5):
      while True:
        try:
            mark = int(input(f"Enter student's subject {j} mark: "))

            if mark < 0 or mark > 100:
                    raise ValueError("Marks must be between 0 and 100")
            
            marks.append(mark)
            j+=1
            break

        except ValueError as e:
                print("Invalid input:", e)

    return name             



def total_mark():
   total = sum(marks)
   return total
   

def average_mark():
   average = sum(marks) / len(marks)
   return average
  

def highest_mark():
   high = max(marks)
   return high
 

def lowest_mark():
   low = min(marks)
   return low


def grade():

    total = sum(marks)

    if total >= 450:
        return "Grade O"
    
    elif total >= 400:
        return "Grade A+"
    
    elif total >= 350:
        return "Grade A"
    
    elif total >= 300:
        return "Grade B+"
    
    elif total >= 250:
        return "Grade B"
    
    elif total >= 200:
        return "Grade C"
    
    else:
        return "RA"




def result():

    if sum(marks) >= 200:
       return "PASS"

    else:
        return "FAIL"
    


def show_menu():

    print("\n Student Performance Analyzer")
    print("1. Enter Student Details")
    print("2. Calculate Total Mark")
    print("3. Calculate Average Mark")
    print("4. Calculate Highest Mark")
    print("5. Calculate Lowest Mark")
    print("6. Student's Grade")
    print("7. Student's Result")
    print("8. Exit")

def main():

    while True:

        show_menu()

        choice = input("Enter your choice: ")

        if choice == "1":
            print(f"Student's name is  {details()} and student's marks stored successfully")

        elif choice == "2":
            print("Student's total mark is ", total_mark())

        elif choice == "3":
            print("Student's average mark is ", average_mark()) 

        elif choice == "4":
            print("Student's highest mark is ", highest_mark())

        elif choice == "5":
            print("Student's lowest mark is ", lowest_mark()) 

        elif choice == "6":
            print("Student's grade is ", grade()) 

        elif choice == "7": 
            print("Student's result is ", result())             

        elif choice == "8":
            print("Application closed.")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
