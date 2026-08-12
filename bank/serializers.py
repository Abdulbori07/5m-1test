from rest_framework import serializers
from .models import Book


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = ['id', 'title', 'author', 'account', 'money']

    def validate_title(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                'Название банка не может быть пустым.'
            )
        return value

    def validate_author(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                'Имя пользователя не может быть пустым.'
            )
        return value

    def validate_account(self, value):
        if value <= 0:
            raise serializers.ValidationError(
                'Номер счёта должен быть положительным.'
            )
        return value

    def validate_money(self, value):
        if value < 0:
            raise serializers.ValidationError(
                'Баланс не может быть отрицательным.'
            )
        return value