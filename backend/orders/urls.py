from django.urls import path
from .views import MenuListView,OrderCreateView,OrderDetailView,OrderStatusUpdateView

urlpatterns = [
    path('menu/', MenuListView.as_view(), name='menu'),
    path('orders/', OrderCreateView.as_view(), name='create-order'),
    path('orders/<int:pk>/', OrderDetailView.as_view(), name='order-detail'),
    path('orders/<int:pk>/status/',OrderStatusUpdateView.as_view(), name='order-status-update'),
]