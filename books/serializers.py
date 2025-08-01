from rest_framework import serializers
from .models import Book
from rest_framework.exceptions import ValidationError


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ('id', 'title', 'subtitle', 'content', 'author', 'isbn', 'price')

    def validate(self, data):
        title = data.get('title', None)
        author = data.get('author', None)
    
        if not title.isalpha():
            raise ValidationError(
                {
                    "status": False,
                    "message": f"Book title must be str not {type(title)}"
                }
            )

        if Book.objects.filter(title=title, author=author).exists():
            raise ValidationError(
                {
                    "status": False,
                    "message": f"You cannot save a book with the same book title and author."
                }
            )
        return data

    def validate_price(self, price):
        if price < 0 or price > 99999999:
            return ValidationError(
                {
                    "status": False,
                    "message": "Please type true value for the price"
                }
            )
        




