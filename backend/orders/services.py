import threading
import time

from .models import Order


def simulate_order_status(order_id):
    statuses = [
        ('preparing', 5),
        ('out_for_delivery', 10),
        ('delivered', 10),
    ]

    def update_status():
        for new_status, delay in statuses:
            time.sleep(delay)

            try:
                order = Order.objects.get(id=order_id)
                order.status = new_status
                order.save(update_fields=['status'])
            except Order.DoesNotExist:
                break

    thread = threading.Thread(target=update_status)
    thread.daemon = True
    thread.start()