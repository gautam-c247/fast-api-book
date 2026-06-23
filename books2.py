from fastapi import FastAPI,Path,Query,HTTPException
from typing import Optional
from pydantic import BaseModel,Field
from starlette import status
app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int
    publish_date: int
    
    def __init__(self, id, title, author, description, rating, publish_date):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating
        self.publish_date = publish_date

class BookRequest(BaseModel):
    id: Optional[int] = Field(description="The ID is not needed on the create",default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=3)
    description: str = Field(min_length=10,max_length=1000)
    rating: int = Field(gt=1, lt=6)
    publish_date: int
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "The Great Gatsby",
                "author": "F. Scott Fitzgerald",
                "description": "A novel about the American dream.",
                "rating": 5
            }
        }
    }


BOOKS =[
    Book(1, "The Great Gatsby", "F. Scott Fitzgerald", "A novel about the American dream.", 5, 2010),
    Book(2, "To Kill a Mockingbird", "Harper Lee", "A novel about racial injustice in the Deep South.", 5, 2015),
    Book(3, "1984", "George Orwell", "A dystopian novel about totalitarianism.", 4, 2026),
    Book(4, "Pride and Prejudice", "Jane Austen", "A romantic novel about love and marriage.", 4, 2026),
    Book(5, "The Catcher in the Rye", "J.D. Salinger", "A novel about teenage angst.", 3, 2026),
    Book(6, "The Lord of the Rings", "J.R.R. Tolkien", "A fantasy novel about the battle between good and evil.", 5, 2026)
]
@app.get("/books",status_code=status.HTTP_200_OK)
def read_all_books():
    return BOOKS

@app.get("/books/{book_id}",status_code=status.HTTP_200_OK)
def read_book(book_id:int = Path(gt=0)):
    for book in BOOKS:
        if book.id == book_id:
            return book
    raise HTTPException(status_code=404, detail=f"Book with id {book_id} not found")    
@app.get("/books/",status_code=status.HTTP_200_OK)
def read_book_by_rating(book_rating:int = Query(gt=0,lt=6)):
    books_to_return = []
    for book in BOOKS:
        if book.rating == book_rating:
            books_to_return.append(book)
    return books_to_return

@app.post("/create-book",status_code=status.HTTP_201_CREATED)
def create_book(book_request:BookRequest):
    new_book = Book(**book_request.dict())
    BOOKS.append(find_book_id(new_book))

def find_book_id(book:Book):
    if(len(BOOKS) > 0):
        book.id = BOOKS[-1].id + 1
    else:
        book.id = 1
        
    print(book)
    return book        

@app.put("/books/update_book",status_code=status.HTTP_204_NO_CONTENT)
async def update_book(book:BookRequest):
  book_changed = False
  for i in range(len(BOOKS)):
    if BOOKS[i].id == book.id:
        BOOKS[i] = book
        book_changed = True
  if not book_changed:
    raise HTTPException(status_code=404, detail=f"Book with id {book.id} not found")      

@app.delete("/books/{book_id}",status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id:int = Path(gt=0)):
    for i in range(len(BOOKS)):
        if BOOKS[i].id == book_id:
           BOOKS.pop(i)
           break
@app.get("/books/filter_by_publish_date/")
async def filter_by_publish_date(start_date:int=Query(gt=1999),end_date:int=Query(gt=1999,lt=2027)):
    filtered_books = []
    for book in BOOKS:
        if start_date <= book.publish_date <= end_date:
            filtered_books.append(book)
    return filtered_books