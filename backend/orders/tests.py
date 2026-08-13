from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import MenuItem, Order


class OrderAPITestCase(APITestCase):

    def setUp(self):
        self.menu_item = MenuItem.objects.create(
            name='Chicken Burger',
            description='Grilled chicken burger',
            price=249.00,
            image='https://example.com/burger.jpg'
        )

        self.menu_item_2 = MenuItem.objects.create(
            name='Margherita Pizza',
            description='Classic cheese pizza',
            price=299.00,
            image='https://example.com/pizza.jpg'
        )

    # -------------------------
    # MENU TESTS
    # -------------------------

    def test_get_menu(self):
        response = self.client.get('/api/menu/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)

    # -------------------------
    # CREATE ORDER
    # -------------------------

    def test_create_order(self):
        data = {
            'customer_name': 'Adhi',
            'address': 'Kochi, Kerala',
            'phone': '9876543210',
            'items': [
                {
                    'menu_item_id': self.menu_item.id,
                    'quantity': 2
                }
            ]
        }

        response = self.client.post(
            '/api/orders/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            response.data['customer_name'],
            'Adhi'
        )

        self.assertEqual(len(response.data['items']), 1)

    # -------------------------
    # EMPTY ORDER TEST
    # -------------------------

    def test_create_order_without_items(self):
        data = {
            'customer_name': 'Adhi',
            'address': 'Kochi, Kerala',
            'phone': '9876543210',
            'items': []
        }

        response = self.client.post(
            '/api/orders/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    # -------------------------
    # INVALID MENU ITEM
    # -------------------------

    def test_create_order_with_invalid_menu_item(self):
        data = {
            'customer_name': 'Adhi',
            'address': 'Kochi, Kerala',
            'phone': '9876543210',
            'items': [
                {
                    'menu_item_id': 9999,
                    'quantity': 1
                }
            ]
        }

        response = self.client.post(
            '/api/orders/',
            data,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    # -------------------------
    # GET ORDER
    # -------------------------

    def test_get_order(self):
        order = Order.objects.create(
            customer_name='Adhi',
            address='Kochi, Kerala',
            phone='9876543210'
        )

        response = self.client.get(
            f'/api/orders/{order.id}/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.data['id'],
            order.id
        )

    # -------------------------
    # UPDATE STATUS
    # -------------------------

    def test_update_order_status(self):
        order = Order.objects.create(
            customer_name='Adhi',
            address='Kochi, Kerala',
            phone='9876543210'
        )

        response = self.client.patch(
            f'/api/orders/{order.id}/status/',
            {
                'status': 'preparing'
            },
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            response.data['status'],
            'preparing'
        )

    # -------------------------
    # INVALID STATUS
    # -------------------------

    def test_invalid_order_status(self):
        order = Order.objects.create(
            customer_name='Adhi',
            address='Kochi, Kerala',
            phone='9876543210'
        )

        response = self.client.patch(
            f'/api/orders/{order.id}/status/',
            {
                'status': 'cooking'
            },
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    # -------------------------
    # DELETE ORDER
    # -------------------------

    def test_delete_order(self):
        order = Order.objects.create(
            customer_name='Adhi',
            address='Kochi, Kerala',
            phone='9876543210'
        )

        response = self.client.delete(
            f'/api/orders/{order.id}/'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Order.objects.filter(id=order.id).exists()
        )