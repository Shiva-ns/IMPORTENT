import csv #import csv: Allows you to work with CSV (Comma Separated Values) files in Python.
import os #import os: Provides functions to interact with the operating system, like working with files and directories.


#initialize the tracker with a default file 
DEFAULT_FILE = "expences.csv"

#function to create or switch to a new file

def initialize_file(file_name=DEFAULT_FILE):
    if not os.path.exists(file_name):
        with open(file_name, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount"])
    print(f"Using file: {file_name}")
    return file_name


def add_expense(file_name, date, category, amount):
    try:
         amount  = float(amount)
         with open(file_name, 'a', newline='') as file:
             writer = csv.writer(file)
             writer.writerow([date, category, amount])
         print("Expences added successfully.")
    except ValueError:
        print("Invalid amount. Plese enter a number.")
        
def view_total_expenses(file_name):
    total = 0
    try:
        with open (file_name, 'r') as file:
            reader = csv.reader(file)
            next(reader) #skip header
            for row in reader:
                total += float(row[2])
        print(f"Total Expenses: {total}")
    except Exception as e:
        print(f"Error: {e}")
        
def view_expenses_by_category(file_name, category):
    total = 0
    try:
        with open(file_name, 'r') as file:
            reader = csv.reader(file)
            next(reader) #skip header
            for row in reader:
                if row[1].lower() == category.lower():
                    total += float(row[2])
        print(f"Total Expences in '{category}': {total}")
    except Exception as e:
        print(f"Error: {e}")
        
        
    #Search expences by date range 
def search_expences_by_date(file_name, start_date, end_date):
    try:
        with open(file_name, 'r') as file:
            reader = csv.reader(file)
            next(reader) #skip header
            print(f"Expreses between {start_date} and {end_date}: ")
            for row in reader:
                if start_date <= row[0] <= end_date:
                    print(f"Date: {row[0]}, Category: {row[1]}, Amount: {row[2]}")
    except Exception as e:
        print(f"Error: {e}")
        
def delete_expenses(file_name, date):
    try:
        with open(file_name, 'r') as file:
            reader = csv.reader(file) #rede the contents of the file, row by row, and converts each row into a list of values (e.g., ['2024-11-28', 'Food', '50']).
            lines = list(reader) #next(reader) (Skip header): next(reader) skips the first row of the CSV file, which typically contains the headers (e.g., ["Date", "Category", "Amount"]).
            
        with open(file_name, 'w', newline='') as file:
            writer = csv.writer(file)
            for row in lines:
                if row[0] != date:
                    writer.writerow(row)
        print(f"Deleted expences on {date} (if any).")
    except Exception as e: '''except Exception as e: (Error Handling):
This is part of the try-except block that handles any errors that might occur during the execution of the code inside the try block.

Exception: This is a generic exception class in Python that catches any error (like file-related errors or conversion errors) that occurs during the execution of the code inside the try block.

as e: This part allows you to capture the error message and store it in the variable e.

print(f"Error: {e}"): If an error occurs, this line prints a message with the specific error that occurred. This helps you understand what went wrong.'''
        
             
def export_summary(file_name, output_file):
    try:
        total = 0  #total = 0: This variable will store the overall total of all expenses (the sum of all amounts).
        summary = {} #summary = {}: This dictionary will store the category-wise totals (each category's total amount will be stored as key-value pairs).
        with open(file_name, 'r') as file:
             reader = csv.reader(file)
             next(reader) #skip header
             for row in reader:
                 total += float(row[2])
                 if row[1] in summary:
                     summary[row[1]] += float(row[2])
                 else:
                    summary[row[1]] = float(row[2])
        with open(output_file, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(["Category", "Total Amount"])
            for category, amount in summary.items():
                writer.writerow([category, amount])
            writer.writerow(["Overall Total", total])
            print(f"Summary exported to {output_file}.")
    except Exception as e:
        print(f"Error: {e}")

                                           

# main menu
def main():
    file_name  = initialize_file()
    while True:
        print("\nExpence Trcker menu:")
        print("1. Add Expence")
        print("2. View total Expence")
        print("3. View Expence by category")
        print("4. Search Expence by Date Range")
        print("5. Delete Expence by Date")
        print("6. Export Summary")
        print("7. Switch or Create new file")
        print("8. Exit")
        choice = input("Enter your choice:")

        if choice == "1":
            date = input ("Enter date (YYY-MM-DD): ")
            category = input("Enter  the Category :")        
            amount = input("Enter the Amont :")
            add_expense(file_name, date, category, amount)
        elif choice == '2':
            view_total_expenses(file_name)
        elif choice == '3':
            category = input("Enter category to view: ")
            view_expenses_by_category(file_name, category)
        elif choice == '4':
            start_date = input("Enter start date (YYY-MM-DD): ")
            end_date = input("Enter end date (YYY-MM-DD): ")
            search_expences_by_date(file_name, start_date, end_date)
        elif choice == '5':
            date = input("Enter the date (YYY-MM-DD) to delete expences: ")
            delete_expenses(file_name, date)
        elif choice == '6':
            output_file = input("Enter output file name (e.g., summary.csv): ")
            export_summary(file_name, output_file)
        elif choice == '7':
            new_file = input("Enter new or existing file name: ")
            file_name = initialize_file(new_file)
        elif choice == '8':
            print("Existing the Expense tracker. Goodbye!")
            break
        else:
            print("Invalied choice. Please try again.")
                 
if __name__ == "__main__":
    main()