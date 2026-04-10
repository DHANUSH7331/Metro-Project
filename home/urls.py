from django.urls import path
from . import views

urlpatterns = [
    path('',views.index,name = 'home'),
    path('book_ticket',views.book_ticket,name='book_ticket'),
    path('qr_scanner',views.Qr_code_scanner,name='qr_scanner'),
]