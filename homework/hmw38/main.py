
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from database import get_db, Base, engine
from models import Book
from schema import BookModel, BookListResponse
from typing import Optional


app = FastAPI()

Base.metadata.create_all(bind=engine)


# def add_initial_books():
#     db = SessionLocal()

#     try:
#         if db.query(Book).count() == 0:
#             books = [
#                 Book(title="ვეფხისტყაოსანი", author="შოთა რუსთაველი", pages=300, is_available=True),
#                 Book(title="დათა თუთაშხია", author="ჭაბუა ამირეჯიბი", pages=700, is_available=True),
#                 Book(title="ჯაყოს ხიზნები", author="მიხეილ ჯავახიშვილი", pages=250, is_available=False),
#                 Book(title="დიდოსტატის მარჯვენა", author="კონსტანტინე გამსახურდია", pages=400, is_available=True)
#             ]

#             db.add_all(books)
#             db.commit()

#     finally:
#         db.close()


# add_initial_books()



@app.get("/books", response_model=BookListResponse)
def get_books(
    available: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    stmt = select(Book)

    if available is not None:
        stmt = stmt.where(Book.is_available == available)

    books = db.scalars(stmt).all()

    return {"books": books}



# @app.get("/books", response_model=BookListResponse)
# def get_books(db: Session = Depends(get_db)):
#     stmt = select(Book)
#     books = db.scalars(stmt).all()

#     return {"books": books}


@app.get("/books/{book_id}", response_model=BookModel)
def get_book_details(book_id: int, db: Session = Depends(get_db)):
    stmt = select(Book).where(Book.id == book_id)
    book = db.scalar(stmt)

    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")

    return book
