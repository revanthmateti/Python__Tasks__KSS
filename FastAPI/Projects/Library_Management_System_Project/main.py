"""Library Management System | FastAPI + MongoDB Atlas
Install: python -m pip install fastapi uvicorn pymongo certifi "pydantic>=2"
Run: python -m uvicorn LMS_Local:app --port 8011
Local use only. Set MONGO_PASSWORD below. Never commit or share the edited file.
Open http://127.0.0.1:8011/docs . Run one worker, without --reload.
Each book ID represents a physical copy. DELETE preserves the document and history.
"""
import certifi

import re
from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
from threading import Lock
from typing import Annotated

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field, StringConstraints
from pymongo import MongoClient, ReturnDocument
from pymongo.errors import DuplicateKeyError, PyMongoError

# Atlas database credentials for local use only
MONGO_HOST = "cluster0.7qqypyc.mongodb.net"
MONGO_USER = "revanthrajmateti_db_user"
MONGO_PASSWORD = "TsciJb40mMw7y65Z"

lock = Lock()


@asynccontextmanager
async def lifespan(app):
    if MONGO_PASSWORD in ("", "YOUR_PASSWORD"):
        raise RuntimeError("Set MONGO_PASSWORD in LMS_Local.py first.")
    client = None
    try:
        client = MongoClient(
            f"mongodb+srv://{MONGO_HOST}/",
            username=MONGO_USER,
            password=MONGO_PASSWORD,
            authSource="admin",
            tlsCAFile=certifi.where(),
            serverSelectionTimeoutMS=20000,
        )
        client.admin.command("ping")
        db = client["lms_db"]
        db.book_issues.create_index("book_id", unique=True,
                                    partialFilterExpression={"active": True})
        app.state.db = db
    except (PyMongoError, ValueError) as exc:
        if client is not None:
            client.close()
        code = getattr(exc, "code", None)
        reason = {18: "Check Atlas database username and password.",
                  8000: "Check Atlas credentials and permissions.",
                  13: "Check readWrite access to lms_db."}.get(
                      code, "Check cluster address, network, IP access and database permissions.")
        raise RuntimeError(f"MongoDB {type(exc).__name__} (code {code}). {reason}") from None
    try:
        yield
    finally:
        client.close()


app = FastAPI(title="Library Management System", lifespan=lifespan)
Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=150)]
ID = Annotated[int, Field(gt=0, le=2147483647)]


class BookDetails(BaseModel):
    title: Text
    author: Text
    category: Text
    isbn: Text | None = None
    publication_year: int | None = Field(None, ge=1, le=9999)


class Book(BookDetails):
    id: ID


class Issue(BaseModel):
    member_name: Text
    email: Text = Field(pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
    days: int = Field(14, ge=1, le=90)


def book_fields(data):
    # Reuse author and category records by normalized name.
    db = app.state.db
    fields = data.model_dump(exclude={"id"})
    for key, collection in [("author", db.authors), ("category", db.categories)]:
        name = fields[key]
        ref = name.casefold()
        collection.update_one({"_id": ref}, {"$setOnInsert": {"name": name}}, upsert=True)
        fields[key + "_id"] = ref
    return fields


def find_book(id):
    book = app.state.db.books.find_one({"_id": id, "deleted": False})
    if not book:
        raise HTTPException(404, "Book not found")
    return book


def list_books(query, issued=None):
    db = app.state.db
    active = {r["book_id"]: r for r in db.book_issues.find({"active": True})}
    result = []
    for book in db.books.find({"deleted": False, **query}).sort("_id", 1):
        key = book.pop("_id")
        book.pop("deleted")
        loan = active.get(key)
        if issued is not None and bool(loan) != issued:
            continue
        result.append({"id": key, **book, "available": loan is None,
                       "issued_to": loan["member_name"] if loan else None,
                       "due_date": loan["due_date"] if loan else None})
    return result


@app.post("/books", status_code=201)
def add_book(data: Book):
    with lock:
        if app.state.db.books.find_one({"_id": data.id}):
            raise HTTPException(409, "ID already used. Choose another copy ID.")
        app.state.db.books.insert_one({"_id": data.id, "deleted": False, **book_fields(data)})
        return list_books({"_id": data.id})[0]


@app.get("/books")
def all_books():
    return list_books({})


@app.get("/books/{id}")
def get_book(id: ID):
    rows = list_books({"_id": id})
    if not rows:
        raise HTTPException(404, "Book not found")
    return rows[0]


@app.put("/books/{id}")
def edit_book(id: ID, data: BookDetails):
    with lock:
        find_book(id)
        app.state.db.books.update_one({"_id": id}, {"$set": book_fields(data)})
        return get_book(id)


@app.delete("/books/{id}")
def delete_book(id: ID):
    with lock:
        find_book(id)
        db = app.state.db
        if db.book_issues.find_one({"book_id": id, "active": True}):
            raise HTTPException(409, "Return the book before deleting it")
        # Keep the history and reserve the old copy ID.
        db.books.update_one({"_id": id}, {"$set": {"deleted": True}})
        return {"deleted": id}


@app.post("/issue-book/{id}")
def issue_book(id: ID, data: Issue):
    with lock:
        find_book(id)
        db = app.state.db
        if db.book_issues.find_one({"book_id": id, "active": True}):
            raise HTTPException(409, "Already issued")
        email = data.email.lower()
        now = datetime.now(timezone.utc)
        db.members.update_one({"_id": email}, {"$set": {"name": data.member_name},
                              "$setOnInsert": {"joined": now}}, upsert=True)
        loan = {"book_id": id, "member_id": email, "member_name": data.member_name,
                "issue_date": now, "due_date": now + timedelta(days=data.days),
                "return_date": None, "active": True}
        try:
            db.book_issues.insert_one(loan.copy())
        except DuplicateKeyError:
            raise HTTPException(409, "Already issued") from None
        loan.pop("_id", None)
        return loan


@app.post("/return-book/{id}")
def return_book(id: ID):
    with lock:
        find_book(id)
        loan = app.state.db.book_issues.find_one_and_update(
            {"book_id": id, "active": True},
            {"$set": {"active": False, "return_date": datetime.now(timezone.utc)}},
            return_document=ReturnDocument.AFTER)
        if not loan:
            raise HTTPException(409, "Book is already available")
        loan.pop("_id", None)
        return loan


@app.get("/available-books")
def available_books():
    return list_books({}, issued=False)


@app.get("/issued-books")
def issued_books():
    return list_books({}, issued=True)


@app.get("/search-book/{title}")
def search_book(title: Text):
    return list_books({"title": {"$regex": re.escape(title), "$options": "i"}})
