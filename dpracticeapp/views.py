import json
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from .models import Book

#read
def book_list(request):
    if request.method == "GET":
     books = Book.objects.all().values('id','title','author','published_date')
     return JsonResponse(list(books), safe= False)

#create
@csrf_exempt
def book_create(request):
    if request.method == 'POST':
        data = json.loads(request.body)

        book = Book.objects.create(
            id=data.get('id'),
            title=data.get('title'),
            author=data.get('author'),
            published_date=data.get('published_date')
        )

        return JsonResponse({
            'message': 'Book created successfully',
        }, status=201)
#update
@csrf_exempt
def book_update(request,pk):
    book = get_object_or_404(Book,pk =pk)
    #book = Book.objects.get(pk=pk)
    if request.method == 'PUT':
        data = json.loads(request.body)
        book.title = data.get('title')
        book.author = data.get('author')
        published_date = data.get('published_date')
        book.save()
        return JsonResponse({'message':'Book updated'},status=200)

@csrf_exempt
def book_delete(request,pk):
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'DELETE':
        book.delete()
        return JsonResponse({'message': 'Book deleted'}, status=200)


