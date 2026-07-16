books = ["matilda", "harry potter", "wonder", "the jungle book", "charlie"]
copy_counts = [4, 0, 6, 3, 2]
late_fees = [5, 8, 4, 6, 7]
library = {}
for i in range(len(books)):
    library[books[i]] = copy_counts[i]
print("Full Library Stock:", library)
available_books = []
for book in books:
    if library[book] > 0:
        available_books.append(book)
print("Books Available:", available_books)
chosen_book = input("Which book do you want to borrow? ")
if chosen_book not in library:
    print("This book is not in the library.")
elif library[chosen_book] == 0:
    print(chosen_book, "is currently unavailable.")
else:
    extra_fee = int(input("Enter the extra library fee: "))
    updated_fees = []
    for fee in late_fees:
        updated_fees.append(fee + extra_fee)
    print("Updated Late Fees:", updated_fees)
    index = books.index(chosen_book)
    chosen_fee = updated_fees[index]
    print("Late Fee for", chosen_book, ":", chosen_fee)
    library[chosen_book] -= 1
    print(chosen_book, "borrowed successfully!")
    print("Remaining Copies:", library[chosen_book])
print("\n===== LIBRARY BOOK AVAILABILITY CHECKER =====")
print("Book Borrowed:", chosen_book)
if chosen_book in library:
    print("Updated Library Stock:", library)
print("============================================")