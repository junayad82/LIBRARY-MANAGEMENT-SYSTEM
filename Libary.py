import json
from pathlib import Path
from datetime import datetime


DATA_FILE = Path(__file__).resolve().parent / "books.json"

def load_books():
    if not DATA_FILE.exists():
        return [] 

    
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            libary = json.load(file)
            return libary if isinstance(libary, list) else []
    except (json.JSONDecodeError,OSError):
        print("Error: Could not load data from the file.")
        return []


def save_books(books):
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(books, file, ensure_ascii=False, indent=2)
    except OSError:
        print("Error: Could not save data from the file.")


def add_books(books):
    name = input("Enter book name: ").strip()
    if not name:
        print("Book name connot be empty.")
        return
    author = input("Enter book author name: ")
    if not author:
        print("Author name cannot be empty")
        return

    try:
        price = float(input("Enter book price: ").strip())
        if price <= 0:
            price("Error: The Price must be greater than zero.")         
    except ValueError:
        print("Error: Please enter a valid amount")
        return

    try:
        stock = int(input("Enter book stock: ").strip())
        if stock <= 0:
            print("Error: The stock must be greater than zero.")
            return
    except ValueError:
        print("Error: Pleas enter a valid integer.")
        return

    book = {
        "name": name,
        "author": author,
        "price": round(price, 2),
        "stock":stock,
        "available": True,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),        
    }

    books.append(book)
    save_books(books)
    print("Book added successfully!")

def view_books(books):
    if not books:
        print("No book found!")
        return

    print("\n---- BOOKS LIST ----")
    for index, book in enumerate(books, start=1):
        status = "[in stock ✔]" if book.get("available") else "[Stock out😓]"
        print(f"{index}. Book name: {book['name']} - Author name: {book['author']} - Price: {book['price']} - (Stock: {book['stock']}) - {status} - [{book['date']}]")

def search_books(books):
    if not books:
        print("No book found!")
        return

    keyword = input("Enter keyword to search: ").strip().lower()
    if not keyword:
        print("Keyword coannot be empty.")
        return
    
    found = False

    print(f"\n---- SEARCH RESULT FOR '{keyword}'----")

    for index, book in enumerate(books, start=1):
        if keyword in book.get("name", "").lower():
            status = "[in stock ✔]" if book.get("available") else "[Stock out😓]"
            print(f"{index}. Book name: {book['name']} - Author name: {book['author']} - Price: {book['price']} - (Stock: {book['stock']}) - {status} - [{book['date']}]")
            found = True
    if not found:
        print("No matching book found!")

def sell_books(books):
    if not books:
        print("No book found!")
        return

    view_books(books)

    try:
        number = int(input("\nEnter book number to sell: ").strip())
        if number < 1 or number > len(books):
            print("Please provide a valid book number.")
            return
    except ValueError:
        print("Please enter a valid integer.")
        return

    selected_book = books[number - 1]

    if selected_book["stock"] <= 0:
        print(f"Sorry!'{selected_book['name']}' currently out of stock!")
        return

    try:
        quantity = int(input(f"Enter '{selected_book['name']}' quantity to sell (Available quantity: [{selected_book['stock']}]): ").strip())
        if selected_book["stock"] <= 0:
            print("Quantity must be greater than zero!")
            return
        if quantity > selected_book["stock"]:
            print(f"Not enough stock! Only [{selected_book['stock']}] copies available.")
            return
    except ValueError:
        print("Please enter a valid integer!")
        return

    if selected_book["stock"] == 0:
        selected_book["available"] = False

    total_bill = round(selected_book["stock"] * quantity, 2)
    save_books(books)
    print(f"Sold {quantity} copy/copies of '{selected_book['name']}'! Total Bill: {total_bill} tk")


def delete_books(books):
    if not books:
        print("No book found!")
        return

    view_books(books)

    try:

      number = int(input("Enter book number to delete: ").strip())
      if number < 1 or number > len(books):
          print("Please enter a valid number from the list.")
          return
    except ValueError:
        print("Enter a valid integer.")
        return

    remove = books.pop(number - 1)
    save_books
    print(f"Book {remove['name']} delete successfully!")


def update_books(books):
    if not books:
        print("No book found!")
        return

    view_books(books)

    try:
        number = int(input("\nEnter book number to update: ").strip())
        if number < 1 or number > len(books):
            print("Please provide a valid book number.")
            return
    except ValueError:
        print("Please enter a valid integer.")
        return

    book = books[number - 1]
    print("\n--- Leave blank and press Enter to keep current value ---")

    # ১. নাম আপডেট
    new_name = input(f"New book name [{book['name']}]: ").strip()
    if new_name:
        book["name"] = new_name

    # ২. লেখকের নাম আপডেট
    new_author = input(f"New author name [{book['author']}]: ").strip()
    if new_author:
        book["author"] = new_author

    # ৩. দাম আপডেট
    new_price_input = input(f"New price [{book['price']}]: ").strip()
    if new_price_input:
        try:
            new_price = float(new_price_input)
            if new_price > 0:
                book["price"] = round(new_price, 2)
            else:
                print("Invalid price (must be > 0). Keeping old price.")
        except ValueError:
            print("Invalid number. Keeping old price.")

    # ৪. স্টক আপডেট
    new_stock_input = input(f"New stock [{book['stock']}]: ").strip()
    if new_stock_input:
        try:
            new_stock = int(new_stock_input)
            if new_stock >= 0:
                book["stock"] = new_stock
                # নতুন স্টক ০-এর বেশি হলে আবার In Stock হবে, আর ০ হলে Stock Out হবে
                book["available"] = new_stock > 0
            else:
                print("Invalid stock (cannot be negative). Keeping old stock.")
        except ValueError:
            print("Invalid integer. Keeping old stock.")

    save_books(books)
    print(f"Book '{book['name']}' updated successfully!")


def main():
    books = load_books()

    while True:
        print("\nLibrary Mnagement System")
        print("1. Add books.")
        print("2. View book.")
        print("3. Search book.")
        print("4. Sell book.")
        print("5. Delete book.")
        print("6. Update book.")
        print("7. Exit.")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_books(books)
        elif choice == "2":
            view_books(books)
        elif choice == "3":
            search_books(books)
        elif choice == "4":
            sell_books(books)
        elif choice == "5":
            delete_books(books)
        elif choice == "6":
            update_books(books)
        elif choice == "7":
            print("Good bye!")
        else:
            print("Inavalid choice")


if __name__ == "__main__":
    main()
    