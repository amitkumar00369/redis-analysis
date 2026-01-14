from django.urls import path
from .views import CreateUser, creatBook,createAuthor,getBook,getAuthors

urlpatterns = [
    path('createBook',creatBook.as_view(),name='creatBook'),
    path('createAuth',createAuthor.as_view(),name='createAuthor'),
    path('getBook',getBook.as_view(),name='getBook'),
    path('getAuthors',getAuthors.as_view(),name='getAuthors'),
    path("createUser",CreateUser.as_view())
]