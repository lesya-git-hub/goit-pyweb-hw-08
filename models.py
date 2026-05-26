from mongoengine import Document, StringField, BooleanField, EmailField

from mongoengine import (
    connect, Document, StringField, ListField,
    ReferenceField, BooleanField, EmailField
)

connect(
    db="quotes_hw",
    host="mongodb://localhost:27017/quotes_hw"
)

class Author(Document):
    fullname = StringField(required=True, unique=True)
    born_date = StringField()
    born_location = StringField()
    description = StringField()

    meta = {"collection": "authors"}


class Quote(Document):
    tags = ListField(StringField())
    author = ReferenceField(Author, required=True)
    quote = StringField(required=True)

    meta = {"collection": "quotes"}


class Contact(Document):
    fullname = StringField(required=True)
    email = EmailField(required=True)
    sent = BooleanField(default=False)

    meta = {"collection": "contacts"}