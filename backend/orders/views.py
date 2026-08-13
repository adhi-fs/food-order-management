from django.db import transaction
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .services import simulate_order_status
from .models import MenuItem, Order, OrderItem
from .serializers import MenuItemSerializer,OrderSerializer


class MenuListView(APIView):

    def get(self, request):
        menu_items = MenuItem.objects.all()
        serializer = MenuItemSerializer(menu_items, many=True)

        return Response(serializer.data)


class OrderCreateView(APIView):

    @transaction.atomic
    def post(self, request):

        customer_name = request.data.get('customer_name')
        address = request.data.get('address')
        phone = request.data.get('phone')
        items = request.data.get('items')

        # Basic validation
        if not customer_name or not address or not phone:
            return Response(
                {
                    'error': 'Customer name, address and phone are required.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        if not items:
            return Response(
                {
                    'error': 'Order must contain at least one item.'
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        # Create order
        order = Order.objects.create(
            customer_name=customer_name,
            address=address,
            phone=phone
        )

        # Create order items
        for item in items:

            menu_item_id = item.get('menu_item_id')
            quantity = item.get('quantity')

            # Check whether menu item and quantity are provided
            if not menu_item_id or not quantity:
                return Response(
                    {
                        'error': 'Menu item and quantity are required.'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Validate quantity
            try:
                quantity = int(quantity)
            except (ValueError, TypeError):
                return Response(
                    {
                        'error': 'Quantity must be a valid number.'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            if quantity <= 0:
                return Response(
                    {
                        'error': 'Quantity must be greater than zero.'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Find menu item
            try:
                menu_item = MenuItem.objects.get(id=menu_item_id)
            except MenuItem.DoesNotExist:
                return Response(
                    {
                        'error': f'Menu item {menu_item_id} does not exist.'
                    },
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Create order item
            OrderItem.objects.create(
                order=order,
                menu_item=menu_item,
                quantity=quantity,
                price=menu_item.price
            )
            
        #start simulated order status update after transaction commits
        transaction.on_commit(
            lambda: simulate_order_status(order.id)
        )
        # Return created order
        return Response(
            OrderSerializer(order).data,
            status=status.HTTP_201_CREATED
        )
        
        
        
        
class OrderDetailView(APIView):

    def get(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
        except Order.DoesNotExist:
            return Response(
                {'error': 'Order not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = OrderSerializer(order)
        return Response(serializer.data)

    def delete(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
        except Order.DoesNotExist:
            return Response(
                {'error': 'Order not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        order.delete()

        return Response(
            {'message': 'Order deleted successfully.'},
            status=status.HTTP_204_NO_CONTENT
        )
    
class OrderStatusUpdateView(APIView):

    def patch(self, request, pk):
        try:
            order = Order.objects.get(pk=pk)
        except Order.DoesNotExist:
            return Response(
                {'error': 'Order not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        new_status = request.data.get('status')

        valid_statuses = dict(Order.STATUS_CHOICES)

        if new_status not in valid_statuses:
            return Response(
                {
                    'error': 'Invalid status.',
                    'valid_statuses': list(valid_statuses.keys())
                },
                status=status.HTTP_400_BAD_REQUEST
            )

        order.status = new_status
        order.save(update_fields=['status'])

        return Response(OrderSerializer(order).data)