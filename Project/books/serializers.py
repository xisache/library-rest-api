from rest_framework import serializers
from .models import Book
from rest_framework.exceptions import ValidationError


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = "__all__"

    def validate(self, data):
        title = data.get('title', None)
        author = data.get('author', None)

        if not title.isalpha():
            raise ValidationError(
                {
                    'status': False,
                    'message': f"Book title must be str not {type(title)}"
                }
            )

        # if Book.objects.filter(title=title, author=author).exists():
        #     raise ValidationError(
        #         {
        #             "status": False,
        #             "message": "You cannot save a book with the sama book title and author"
        #         }
        #     )
        #
        # return validated_data
