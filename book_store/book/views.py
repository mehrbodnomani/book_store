from django.shortcuts import render
import json
from django.http import HttpResponse, JsonResponse
import datetime
from django.views.decorators.csrf import csrf_exempt
from book.models import Book
from book.forms import CreateBook




def current_datetime(request):
    print('request method is', request.method)
    now = datetime.datetime.now()
    html = 'this is MFT'
    return HttpResponse(html)


def current_datetime2(request):
    print('request method is', request.method)
    now = datetime.datetime.now()
    html = 'this is MFT sec'
    return HttpResponse(html)




def get_all_books(request):
    books = list(Book.objects.values_list())
    return JsonResponse(books , safe=False)


def index(request):
    return render(request, 'base.html')



@csrf_exempt
def create_book(request):
    if request.method == "POST":
        print("request is POST")
        body = json.loads(request.body.decode("utf-8"))
        body["published_date"] = datetime.datetime.now()
        form = CreateBook(body)
        if form.is_valid():
            book = form.save()
            return JsonResponse({"book_id" : book.id})
        return JsonResponse({"error" : "Data format is not correct"})


    elif request.method == "GET":
        books = list(Book.objects.values_list())
        return JsonResponse(books, safe=False)
    
