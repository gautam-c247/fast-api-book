from fastapi import FastAPI, Body

app = FastAPI()

BOOKS = [
    {"id": 1, "title": "Book 1", "author": "Author 1", "category": "Fiction"},
    {"id": 2, "title": "Book 2", "author": "Author 2", "category": "Non-Fiction"},
    {"id": 3, "title": "Book 3", "author": "Author 3", "category": "Fiction"},
    {"id": 4, "title": "Book 4", "author": "Author 4", "category": "Non-Fiction"},
    {"id": 5, "title": "Book 5", "author": "Author 5", "category": "Fiction"},
    {"id": 6, "title": "Book 6", "author": "Author 6", "category": "Non-Fiction"},
]


@app.get("/books")
async def read_all_books():
    return BOOKS


@app.get("/books/title/{book_title}")
async def read_book(book_title: str):
    for book in BOOKS:
        if book["title"].casefold() == book_title.casefold():
            return book
    return {"message": "Book not found"}


@app.get("/books/")
async def read_category_by_query(category: str):
    books_to_return = []

    for book in BOOKS:
        if book["category"].casefold() == category.casefold():
            books_to_return.append(book)

    return books_to_return


@app.get("/books/author/{book_author}")
async def read_author_category_by_query(book_author: str, category: str):
    books_to_return = []

    for book in BOOKS:
        if (
            book["author"].casefold() == book_author.casefold()
            and book["category"].casefold() == category.casefold()
        ):
            books_to_return.append(book)

    return books_to_return


@app.post("/books/create_book")
async def create_book(new_book=Body()):
    BOOKS.append(new_book)
    
@app.put("/books/update_book")
async def update_book(updated_book=Body()):
   for i in range(len(BOOKS)):
     if BOOKS[i].get("title").casefold() == updated_book.get("title").casefold():
        BOOKS[i] = updated_book
        
@app.delete("/books/delete_book")
async def delete_book(book_title: str):
    for i in range(len(BOOKS)):
        if BOOKS[i].get("title").casefold() == book_title.casefold():
            del BOOKS[i]
            return {"message": "Book deleted successfully"}
    return {"message": "Book not found"}

@app.get('/book/{author_name}')
async def book_by_author(author_name: str):
    books_to_return = []
    for book in BOOKS:
        if book["author"].casefold() == author_name.casefold():
            books_to_return.append(book)
    return books_to_return       