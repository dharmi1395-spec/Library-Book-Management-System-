# -*- coding: utf-8 -*-
"""
Created on Wed May 21 11:39:23 2025

@author: dharmi
"""

"""
Author: Dharmi Rajendrabhai Gajera
Date: Started 04/04/2025
Task: INFT1004 Assignment 2 – Library Book Management System Part 2
"""

import matplotlib.pyplot as plt
import sys



# Inventory and loan tracking dictionaries
inventory = {}
books_on_loan = {}

# inventory load from file 
def initialise_inventory():
    try:
        with open("LibraryInventory.txt", "r") as file:
            for line in file:
                parts = line.strip().split(',')
                if len(parts) == 2:
                    genre, volume = parts
                    inventory[genre] = int(volume)
                    books_on_loan[genre] = 0
        print("Inventory loaded from file successfully.\n")
    except FileNotFoundError:
        print("File was not found. Starting with empty inventory.")
        

# Function to add new genre
def add_new_genre():
    while True:
        new_genre = input("Enter new genre name: ").strip().title()
        if new_genre in inventory:
            print("Genre already exists. Try another.")
        else:
            try:
                genre_volume = int(input("Enter initial number of books: "))
                if genre_volume < 0:
                    print("Please enter positive numbers only.")
                    continue
                inventory[new_genre] = genre_volume
                books_on_loan[new_genre] = 0
                print(f"Genre {new_genre} added with {genre_volume} books.")
                break
            except ValueError:
                print("Invalid input. Please enter a number.")


# Function to Checkout a book
def checkout_book():
    genre = input("Enter genre to check out: ").capitalize()
    if genre in inventory:
        try:
            qty = int(input("How many books to checkout? "))
            if qty <= 0:
                print("Quantity must be positive.")
            elif qty > inventory[genre]:
                print("Not enough stock to checkout.")
            else:
                inventory[genre] -= qty
                books_on_loan[genre] += qty
                print(f"{qty} {genre} books checked out.")
        except ValueError:
            print("Enter valid number.")
    else:
        print("Invalid genre.")

# Function to Return a book
def return_book():
    genre = input("Enter genre to return: ").capitalize()
    if genre in books_on_loan:
        try:
            qty = int(input("How many books do you want to return? "))
            if qty <= 0:
                print("Quantity must be positive.")
            elif qty > books_on_loan[genre]:
                print("You cannot return more than checked out.")
            else:
                inventory[genre] += qty
                books_on_loan[genre] -= qty
                print(f"{qty} {genre} books returned.")
        except ValueError:
            print("Enter valid number.")
    else:
        print("Invalid genre.")

# Function for Inventory analysis with matplotlib
def inventory_analysis():
    print("\nInventory Analysis")
    for genre, volume in inventory.items():
        if volume >= 10:
            status = "High"
        elif volume >= 5:
            status = "OK"
        else:
    
            status = "Low"
        print(f"{genre}: {volume} books - {status} stock")

    plt.bar(inventory.keys(), inventory.values())
    plt.title("Inventory Status")
    plt.xlabel("Genre")
    plt.ylabel("Books Available")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Function to Restock
def restock_inventory():
    for genre in inventory:
        try:
            add = int(input(f"How many book do you want to restock in {genre}? "))
            if add < 0:
                print("Invalid amount.")
            else:
                inventory[genre] += add
                print(f"{genre} restocked with {add} books.")
        except:
            print("Enter valid number.")

# Quantity display
def quantity_of_books():
    total = sum(inventory.values())
    print(f"Total books in library: {total}")
    
# Save to file
def save_inventory():
    try:
        with open("LibraryInventory.txt", "w") as file:
            for genre in inventory:
                file.write(f"{genre},{inventory[genre]}\n")
        print("Inventory saved successfully.\n")
    except Exception as e:
        print(f"Error in saving inventory: {e}")


# Menu
def display_menu():
    print("\nLibrary Menu")
    print("1. Add New Genre")
    print("2. Check out a book")
    print("3. Return a book")
    print("4. Inventory analysis")
    print("5. Restock inventory")
    print("6. Quantity of books")
    print("7. Save Inventory")
    print("8. Quit")

def main():
    initialise_inventory()
    while True:
        display_menu()
        choice = input("Choose option (1-8): ")
        if choice == '1':
            add_new_genre()
        elif choice == '2':
            checkout_book()
        elif choice == '3':
            return_book()
        elif choice == '4':
            inventory_analysis()
        elif choice == '5':
            restock_inventory()
        elif choice == '6':
            quantity_of_books()
        elif choice == '7':
            save_inventory()
        elif choice == '8':
            print("Goodbye! Changes saved.")
            save_inventory()
            break
        else:
            print("Invalid option. Select 1-8.")

# Run
main()
