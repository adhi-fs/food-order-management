from rest_framework import serializers
from .models import MenuItem, Order, OrderItem


class MenuItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenuItem
        fields = ['id', 'name', 'description', 'price', 'image']


class OrderItemSerializer(serializers.ModelSerializer):
    menu_item = MenuItemSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = ['id', 'menu_item', 'quantity', 'price']


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = [
            'id',
            'customer_name',
            'address',
            'phone',
            'status',
            'created_at',
            'items',
        ]
        read_only_fields = [
            'id',
            'status',
            'created_at',
            'items',
        ]

    def validate_customer_name(self, value):
        if not value.strip():
            raise serializers.ValidationError(
                'Customer name cannot be empty.'
            )
        return value

    def validate_phone(self, value):
        if not value.isdigit():
            raise serializers.ValidationError(
                'Phone number must contain only digits.'
            )

        if len(value) < 10 or len(value) > 15:
            raise serializers.ValidationError(
                'Enter a valid phone number.'
            )

        return value