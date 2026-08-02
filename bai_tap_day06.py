from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

#BÀI 1

class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    pages: int

class BookResponse(BookCreate):
    id: int


books_db = []
book_id_counter = 1


#BÀI 2

@app.post("/books", response_model=BookResponse)
def create_book(book: BookCreate):
    global book_id_counter
    
    book_dict = book.model_dump()
    book_dict["id"] = book_id_counter
    
    books_db.append(book_dict)
    book_id_counter += 1
    
    return book_dict


@app.get("/books/{id}", response_model=BookResponse)
def get_book(id: int):
    for book in books_db:
        if book["id"] == id:
            return book
            
    raise HTTPException(status_code=404, detail="Book not found")