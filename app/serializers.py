from rest_framework import serializers
from app.models import Book, Author

class AuthorReadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Author
        fields = ["id", "first_name"]

class BookSerializer(serializers.ModelSerializer):
    # author = AuthorReadSerializer(read_only=True)
    class Meta:
        model = Book
        fields = ["id", "title", "year", "author"]



class AuthorSerializer(serializers.ModelSerializer):
    books = BookSerializer(many=True, read_only=True)
    class Meta:
        model = Author
        fields = ["id", "first_name", "books"]
