from django.urls import path
from rest_framework.routers import SimpleRouter
from .views import BookListApiView, BookListCreateApiView, BookDeleteApiView, \
    BookDetailApiView, BookUpdateApiView, BookUpdateDeleteApiView, BookViewset


router = SimpleRouter()
router.register('books', BookViewset, basename="books")


urlpatterns = [
    path('books/', BookListApiView.as_view(),),
    path('books-create/', BookListCreateApiView.as_view(),),
    path('books/<int:pk>/', BookDetailApiView.as_view(),),
    path('books/<int:pk>/update/', BookUpdateApiView.as_view(),),
    path('books/<int:pk>/delete/', BookDeleteApiView.as_view(),),
    path('books/<int:pk>/update-delete/', BookUpdateDeleteApiView.as_view(),),
]

# urlpatterns += router.urls
