from .models import Book
from .serializers import BookSerializer
from rest_framework.generics import ListAPIView, ListCreateAPIView, RetrieveAPIView, \
    RetrieveDestroyAPIView, RetrieveUpdateDestroyAPIView, RetrieveUpdateAPIView, CreateAPIView
from rest_framework.views import APIView, Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework import viewsets

# BOOK LIST VIEW

# class BookListApiView(ListAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer


class BookListApiView(APIView):

    def get(self, request):
        books = Book.objects.all()
        serializer_data = BookSerializer(books, many=True).data
        data = {
            "status": f"Returned {len(books)} books",
            "books": serializer_data
        }
        return Response(data)



# BOOK CREATE VIEW


# class BookCreateApiView(CreateAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer


class BookCreateApiView(APIView):

    def post(self, request):
        data = request.data
        serializer = BookSerializer(data=data)
        if serializer.is_valid(raise_exception=True):
            books = serializer.save()
            data = {
                "status": "Books are saved to the database",
                "books": books,
            }
            return Response(data)

        # else:
        #     data = {
        #         "status": False,
        #         "message": "Serializer is not valid"
        #     }
        #     return Response(
        #         data=data,
        #         status=status.HTTP_400_BAD_REQUEST
        #     )



class BookListCreateApiView(ListCreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer



# BOOK DETAIL VIEW

# class BookDetailApiView(RetrieveAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer


class BookDetailApiView(APIView):

    def get(self, request, pk):
        try:
            book = Book.objects.get(id=pk)
            serializer_data = BookSerializer(book).data
            data = {
                "status": "Successfull",
                "book": serializer_data
            }
            return Response(data)
        except Exception:
            return Response(
                {
                    "status": False,
                    "message": "Book is not found",
                },
                status=status.HTTP_404_NOT_FOUND
            )
    

# BOOK UPDATE VIEW

# class BookUpdateApiView(RetrieveUpdateAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer


class BookUpdateApiView(APIView):
    
    def put(self, request, pk):
        book = get_object_or_404(Book.objects.all(), id=pk)
        data = request.data
        serializer = BookSerializer(instance=book, data=data, partial=True)
        if serializer.is_valid(raise_exception=True):
            book_saved = serializer.save()
        return Response(
            {
                "status": True,
                "message": f"Book {book_saved} updated successfully"
            }
        )



# BOOK DELETE VIEW


# class BookDeleteApiView(RetrieveDestroyAPIView):
#     queryset = Book.objects.all()
#     serializer_class = BookSerializer


class BookDeleteApiView(APIView):

    def delete(self, request, pk):
        try:
            book = Book.objects.get(id=pk)
            book.delete()
            return Response({
                "status": True,
                "message": "Sucessfully deleted"
            },
            status=status.HTTP_200_OK)
        except Exception:
            return Response({
                "status": False,
                "message": "Book is not found"
            },
            status=status.HTTP_404_NOT_FOUND)


class BookUpdateDeleteApiView(RetrieveUpdateDestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer



class BookViewset(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer