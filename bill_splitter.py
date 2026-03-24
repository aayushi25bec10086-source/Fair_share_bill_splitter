# ---------------------------------------------------------
# Project: Fair Share Bill Splitter
# Course: Python Essentials (Capstone Project)
# Description: A tool to calculate individual shares of a 
#              restaurant bill including tip and taxes.
# ---------------------------------------------------------

def main():
    print("--- Welcome to the Fair Share Bill Splitter ---")
    print("Helping you split the bill without the headache.\n")

    try:
        # 1. Get Input from the user
        # We use float() for money and int() for the number of people
        total_bill = float(input("What was the total bill amount? $"))
        tip_percentage = float(input("How much tip would you like to give (in %)? "))
        number_of_people = int(input("How many people are splitting the bill? "))

        # 2. Perform Calculations
        # Calculate the tip amount based on the percentage
        tip_amount = (total_bill * tip_percentage) / 100
        
        # Calculate the final total including the tip
        grand_total = total_bill + tip_amount
        
        # Divide the grand total by the number of people
        amount_per_person = grand_total / number_of_people

        # 3. Display the Results
        # We use f-strings with :.2f to round the result to 2 decimal places
        print("\n--- Calculation Results ---")
        print(f"Total Bill (with tip): ${grand_total:.2f}")
        print(f"Number of People:      {number_of_people}")
        print("---------------------------------------")
        print(f"EACH PERSON SHOULD PAY: ${amount_per_person:.2f}")
        print("---------------------------------------")

    except ValueError:
        # This block catches errors if the user types letters instead of numbers
        print("\nERROR: Please enter valid numbers (e.g., 150.50 or 15).")
        print("Please restart the program and try again.")

if __name__ == "__main__":
    main()