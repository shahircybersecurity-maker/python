books = ["1984", "To Kill a Mockingbird", "The Great Gatsby", "Pride and Prejudice", "The Catcher in the Rye"]

cart = []
total_price = 0.0
runing = True
while runing:
    if len(cart) < 5:
        print("Available books:")
        for index, book in enumerate(books):
            print(f"{index + 1}. {book}")
        choice = input("Enter the number of the book you want to add to your cart (or 'q' to quit): ")
        if choice.lower() == 'q':
            runing = False
        else:
            try:
                book_index = int(choice) - 1
                if 0 <= book_index < len(books):
                    cart.append(books[book_index])
                    total_price += 10.0  # Assuming each book costs $10
                    print(f"Added '{books[book_index]}' to your cart.")
                else:
                    print("Invalid selection. Please choose a valid book number.")
            except ValueError:
                print("Invalid input. Please enter a number.")