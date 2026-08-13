from django.db import models

# Create your models here.
class MenuItem(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField()
    price=models.DecimalField(max_digits=10, decimal_places=2)
    image=models.URLField()
    
class Order(models.Model):
    STATUS_CHOICES = [
        ('received' , 'Order Received'),
        ('preparing' , 'Preparing'),
        ('out_for_delivery' , 'Out for Delivery'),
        ('delivered' , 'Delivered'),
    ]
    
    customer_name = models.CharField(max_length=100)
    address = models.TextField()
    phone=models.CharField(max_length=20)
    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='received'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"Order #{self.id}"
    
class OrderItem(models.Model):
    order=models.ForeignKey(Order,related_name='items',on_delete=models.CASCADE)
    menu_item=models.ForeignKey(MenuItem,on_delete=models.CASCADE)
    quantity=models.PositiveBigIntegerField()
    price=models.DecimalField(max_digits=10,decimal_places=2)
    
    def __str__(self):
        return f"{self.menu_item.name} x {self.quantity}"