from django.urls import path
from book.views import current_datetime, current_datetime2 , get_all_books , create_book , index
urlpatterns = [
    path('', current_datetime),
    path('view', get_all_books ),
    path("index" , index )
]

