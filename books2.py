from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel,Field
app = FastAPI()

class Book:
    id: int
    title: str
    author: str
    description: str
    rating: int
    
    def __init__(self, id, title, author, description, rating):
        self.id = id
        self.title = title
        self.author = author
        self.description = description
        self.rating = rating

class BookRequest(BaseModel):
    id: Optional[int] = Field(description="The ID is not needed on the create",default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=3)
    description: str = Field(min_length=10,max_length=1000)
    rating: int = Field(gt=1, lt=6)
    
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
    Book(1, "The Great Gatsby", "F. Scott Fitzgerald", "A novel about the American dream.", 5),
    Book(2, "To Kill a Mockingbird", "Harper Lee", "A novel about racial injustice in the Deep South.", 5),
    Book(3, "1984", "George Orwell", "A dystopian novel about totalitarianism.", 4),
    Book(4, "Pride and Prejudice", "Jane Austen", "A romantic novel about love and marriage.", 4),
    Book(5, "The Catcher in the Rye", "J.D. Salinger", "A novel about teenage angst.", 3),
    Book(6, "The Lord of the Rings", "J.R.R. Tolkien", "A fantasy novel about the battle between good and evil.", 5)
]
@app.get("/books")
def read_all_books():
    return BOOKS

@app.post("/create-book")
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
