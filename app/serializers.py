from rest_framework import serializers
from app.models import Book, Author,User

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
        
class LearnSerializer(serializers.Serializer):
    name=serializers.CharField()
class learnModelSerialzer(serializers.ModelSerializer):
    class Meta:
        model= User
        fields = "__all__"
    def validate_first_name(self,value):
        print("welcome masss", value)
            
      