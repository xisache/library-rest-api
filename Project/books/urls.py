from django.urls import path
from .views import BookListApiView, BookUpdateDeleteApiView, \
    BookUpdatApiView, BookDetailApiView, BookListCreatApiView, \
    BookDeleteAPiView

urlpatterns = [
    path('books/', BookListApiView.as_view(), ),
    path('books/create/', BookListCreatApiView.as_view(), ),
    path('books/<int:pk>/', BookDetailApiView.as_view(), ),
    path('books/<int:pk>/update/', BookUpdatApiView.as_view(), ),
    path('books/<int:pk>/delete/', BookDeleteAPiView.as_view(), ),
    path('books/<int:pk>/update-delete/', BookUpdateDeleteApiView.as_view(), ),
]
