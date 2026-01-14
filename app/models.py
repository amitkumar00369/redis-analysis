from operator import index
from django.db import models

# Create your models here.
class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        abstract = True
class Author(BaseModel):
    first_name = models.CharField(max_length=100)
class Book(BaseModel):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author,on_delete=models.CASCADE,related_name="books")
    year = models.IntegerField()
    
    class Meta:
        indexes=[
            models.Index(fields=['title'])
        ]
    def __str__(self):
        print(self)
    def save(self,*args,**kwargs):
        
        
        
class User(BaseModel):
    first_name = models.CharField(max_length=100)
    books = models.ManyToManyField(Book)

