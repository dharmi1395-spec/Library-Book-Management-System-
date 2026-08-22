
# -*- coding: utf-8 -*-
"""
Created on Fri Apr  4 09:45:51 2025

@author: dharmi
"""
#---------------------------------------------
#Author: Dharmi Rajendrabhai Gajera
#Student ID: c3484039
#Date: 04/04/2025, and upload date:29/04/2025
#Task: INFT1004 Assignment 1 Library Book Management System
#---------------------------------------------

# Maximum number of books 
MAX_FICTION = 30
MAX_NONFICTION = 20
MAX_SCIENCE = 15
MAX_HISTORY = 25


# Current inventory levels
inventory = {
    
    "Fiction": 0,
    "Nonfiction": 0,
    "Science": 0,
    "History": 0
}


# Function to check if inventory is valid
def check_inventory_limit(f, nf, s, h):
    if f > MAX_FICTION or nf > MAX_NONFICTION or s > MAX_SCIENCE or h > MAX_HISTORY:
        return False
    else:
        return True


# Function to set starting inventory
def initialise_inventory():
    print(" Initialise Inventory ")
    while True:
        try:
            f = int(input("Please Enter number of Fiction books (max 30): "))
            nf = int(input("Please Enter number of Nonfiction books (max 20): "))
            s = int(input("Please Enter number of Science books (max 15): "))
            h = int(input("Please Enter number of History books (max 25): "))
            
            if f < 0 or nf < 0 or s < 0 or h < 0:
                print(" Please enter positive numbers only. ")
            elif check_inventory_limit(f, nf, s, h):
                inventory["Fiction"] = f
                inventory["Nonfiction"] = nf
                inventory["Science"] = s
                inventory["History"] = h
                print("Inventory successfully set!\n")
                break
            else:
                print("One or more amounts values are out of range .Please try again.\n")
        except ValueError:
            print("ERROR: Invalid Inputs.Enter whole numbers only. \n")


# Function to display the menu
def display_menu():
    print(" Library Menu ")
    print("1. Check out a book")
    print("2. Return a book")
    print("3. Inventory analysis")
    print("4. Restock inventory")
    print("5. Quantity of books")
    print("6. Quit")


# Function to manage check out a book
def checkout_book():
    genre = input("Enter genre to check out(Fiction,Nonfiction,Science,History): ").capitalize()
    if genre in inventory:
        if inventory[genre] > 0:
            inventory[genre] -= 1
            print(f"{genre} book checked out successfully.")
        else:
            print(f" No {genre} books left to check out.")
    else:
        print(" Invalid genre entered.")


# Function to manage return a book
def return_book():
    genre = input("Enter genre to return(Fiction,Nonfiction,Science,History): ").capitalize()
    max_limit = {
        
        "Fiction": MAX_FICTION,
        "Nonfiction": MAX_NONFICTION,
        "Science": MAX_SCIENCE,
        "History": MAX_HISTORY
    }
    if genre in inventory:
        if inventory[genre] < max_limit[genre]:
            inventory[genre] += 1
            print(f"{genre} book returned successfully.")
        else:
            print(f" {genre} inventory is already full.")
    else:
        print(" Invalid genre entered.")


# Function to analyse inventory status
def inventory_analysis():
    print(" Inventory Analysis ")
    for genre in inventory:
        total = inventory[genre]
        max_val = MAX_FICTION if genre == "Fiction" else MAX_NONFICTION if genre == "Nonfiction" else MAX_SCIENCE if genre == "Science" else MAX_HISTORY
        percent = (total / max_val) * 100
        if percent >= 75:
            status = "High"
        elif percent >= 50:
            status = "OK"
        else:
            status = "Low"
        print(f"{genre}: {total} books ({status}).")

# Function to restock books in inventory
def restock_inventory():
    print(" Restock Inventory ")
    for genre in inventory:
        try:
            add = int(input(f"How many books would you like to add to {genre}? "))
            if add < 0:
                print(" Please add positive numbers only.")
            else:
                max_val = MAX_FICTION if genre == "Fiction" else MAX_NONFICTION if genre == "Nonfiction" else MAX_SCIENCE if genre == "Science" else MAX_HISTORY
                if inventory[genre] + add <= max_val:
                    inventory[genre] += add
                    print(f" {genre} restocked successfully.")
                else:
                    print(f" This is too many! Max limit is {max_val}.")
        except:
            print(" Please enter a valid number.")
    print("Inventory restocked!!\n")
    
# Function to display the total quantity of books available
def quantity_of_books():
    total = sum(inventory.values())
    print(f"Total number of books available in the library: {total}")



# Main program loop
def main():
    initialise_inventory()
    while True:
        display_menu()
        choice = input("Choose an option (1-6): ")
        if choice == '1':
            checkout_book()
        elif choice == '2':
            return_book()
        elif choice == '3':
            inventory_analysis()
        elif choice == '4':
            restock_inventory()
        elif choice == '5':
            quantity_of_books()   
        elif choice == "6":
            print(" Thanks for using the Library Managment System. Goodbye!!!")
            break
        else:
            print(" Invalid: Please select 1 to 6.")

# Run the program
main()
