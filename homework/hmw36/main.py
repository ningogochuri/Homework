
from database import Base, engine, session
from models import Book



Base.metadata.create_all(engine)



def add_book(title, author, published_year):
    book = Book(
        title=title,
        author=author,
        published_year=published_year
    )

    session.add(book)
    session.commit()

    print(f"წიგნი '{title}' წარმატებით დაემატა!")



def get_all_books():
    books = session.query(Book).all()

    for book in books:
        print(
            f"ID: {book.id} | "
            f"სათაური: {book.title} | "
            f"ავტორი: {book.author} | "
            f"წელი: {book.published_year} | "
            f"ხელმისაწვდომია: {book.is_available}"
        )


def get_available_books():
    books = session.query(Book).filter(Book.is_available == True).all()

    for book in books:
        print(
            f"ID: {book.id} | "
            f"სათაური: {book.title} | "
            f"ავტორი: {book.author}"
        )



print("\nყველა წიგნი:")
get_all_books()

print("\nხელმისაწვდომი წიგნები:")
get_available_books()



def find_books_by_author(author_name):
    books = session.query(Book).filter(Book.author == author_name).all()

    if books:
        for book in books:
            print(f"ID: {book.id} | სათაური: {book.title} | ავტორი: {book.author}")
    else:
        print("ასეთი ავტორის წიგნი ვერ მოიძებნა!")



print("\nშოთა რუსთაველის წიგნები:")
find_books_by_author("შოთა რუსთაველი")





def borrow_book(book_id):
    book = session.query(Book).filter(Book.id == book_id).first()

    if book:
        if book.is_available:
            book.is_available = False
            session.commit()

            print(f"წიგნი '{book.title}' წარმატებით გაიცა!")
        else:
            print("წიგნი უკვე გატანილია!")
    else:
        print("ასეთი ID-ის მქონე წიგნი არ არსებობს!")


borrow_book(1)



def delete_book(book_id):
    book = session.query(Book).filter(Book.id == book_id).first()

    if book:
        session.delete(book)
        session.commit()

        print(f"წიგნი '{book.title}' წარმატებით წაიშალა!")
    else:
        print("ასეთი ID-ის მქონე წიგნი არ არსებობს!")


delete_book(10)