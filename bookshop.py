books={
    "Python Book": 4,
    "HTML Book": 2,
    "CSS Book": 6
}

Total_books_available= 0

for key, value in books.items():
  print(f"{key}:{value}")
  Total_books_available+=value
print(f"total books:{Total_books_available}") 