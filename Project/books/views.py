from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveAPIView, RetrieveUpdateDestroyAPIView, \
    RetrieveDestroyAPIView, RetrieveUpdateAPIView
from rest_framework.utils.serializer_helpers import ReturnDict

from .models import Book
from .serializers import BookSerializer
from rest_framework.views import APIView, Response


class BookListApiView(ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


# class BookListApiView(APIView):
#
#     def get(self, request: object) -> object:
#         book_data = Book.objects.all()
#         serializable = BookSerializer(Book).data
#         data = {
#             'status': True,
#             'books': serializable
#         }
#         return Response(data)


class BookListCreatApiView(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookDetailApiView(RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookUpdatApiView(RetrieveUpdateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookDeleteAPiView(RetrieveDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookUpdateDeleteApiView(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
