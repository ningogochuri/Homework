from sqlalchemy import String, Integer, Boolean,ForeignKey
from sqlalchemy.orm import Mapped, mapped_column,relationship
from database import Base



class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String, nullable=False)
    author: Mapped[str] = mapped_column(String, nullable=False)
    published_year: Mapped[int] = mapped_column(Integer)
    is_available: Mapped[bool] = mapped_column(Boolean, default=True)
    page_count: Mapped[int | None] = mapped_column(Integer, nullable=True)
    isbn: Mapped[str | None] = mapped_column(String(20), unique=True, nullable=True)
    borrowed_by_id: Mapped[int | None] = mapped_column(
    ForeignKey("readers.id"),
    nullable=True)
    borrowed_by: Mapped["Reader | None"] = relationship(
    back_populates="books")
    


class Reader(Base):
    __tablename__ = "readers"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    full_name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str] = mapped_column(String, unique=True)
    books: Mapped[list["Book"]] = relationship(
    back_populates="borrowed_by")