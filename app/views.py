from django.shortcuts import render
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Author,Book, User
from .serializers import BookSerializer, AuthorSerializer,learnModelSerialzer


# Create your views here.


class creatBook(APIView):
    def post(self,request):
        serializer = BookSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
class createAuthor(APIView):
    def post(self,request):
        serializer = AuthorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

class getBook(APIView):
    def get(self,request):
        books = Book.objects.select_related("author").all()
        data = BookSerializer(books,many=True).data

        return Response(data,status=status.HTTP_200_OK)
class getAuthors(APIView):
    def get(self,request):
        authors = Author.objects.prefetch_related("books").all()
        print(authors)
        data = AuthorSerializer(authors,many=True).data

        return Response(data,status=status.HTTP_200_OK)
    
class CreateUser(APIView):
    def post(self,request):
        data = request.data
        serializer = learnModelSerialzer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response({"message": serializer.data,"status":200},200)
        else:
            return Response({"message":"field requireds","errors": serializer.error_messages},400)
      


