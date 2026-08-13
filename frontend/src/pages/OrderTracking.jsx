import { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { getOrder } from '../services/api';

const statusSteps = [
  {
    key: 'received',
    label: 'Order Received',
  },
  {
    key: 'preparing',
    label: 'Preparing',
  },
  {
    key: 'out_for_delivery',
    label: 'Out for Delivery',
  },
  {
    key: 'delivered',
    label: 'Delivered',
  },
];

function OrderTracking() {
  const { id } = useParams();
  const navigate = useNavigate();

  const [order, setOrder] = useState(null);
  const [error, setError] = useState('');

  useEffect(() => {
    let interval;

    const fetchOrder = async () => {
      try {
        const response = await getOrder(id);
        setOrder(response.data);
        setError('');
      } catch (err) {
        setError('Unable to find this order.');
      }
    };

    fetchOrder();

    // Poll for status changes.
    interval = setInterval(fetchOrder, 3000);

    return () => clearInterval(interval);
  }, [id]);

  if (error) {
    return (
      <div className="error-page">
        <h1>{error}</h1>

        <button onClick={() => navigate('/')}>
          Back to Menu
        </button>
      </div>
    );
  }

  if (!order) {
    return <p>Loading order...</p>;
  }

  const currentStatusIndex = statusSteps.findIndex(
    (step) => step.key === order.status
  );

  return (
    <div className="order-tracking">
      <div className="order-header">
        <p>Order #{order.id}</p>

        <h1>
          {statusSteps[currentStatusIndex]?.label}
        </h1>

        <p>
          Thank you, {order.customer_name}!
        </p>
      </div>

      <div className="status-timeline">
        {statusSteps.map((step, index) => {
          const completed =
            index <= currentStatusIndex;

          return (
            <div
              className={`status-step ${
                completed ? 'completed' : ''
              }`}
              key={step.key}
            >
              <div className="status-circle">
                {completed ? '✓' : index + 1}
              </div>

              <div>
                <h3>{step.label}</h3>

                {index === currentStatusIndex && (
                  <p>Current status</p>
                )}
              </div>
            </div>
          );
        })}
      </div>

      <div className="order-details">
        <h2>Order Details</h2>

        {order.items.map((item) => (
          <div
            className="order-item"
            key={item.id}
          >
            <div>
              <strong>{item.menu_item.name}</strong>

              <p>
                ₹{item.price} × {item.quantity}
              </p>
            </div>

            <strong>
              ₹
              {(
                Number(item.price) *
                item.quantity
              ).toFixed(2)}
            </strong>
          </div>
        ))}

        <hr />

        <div className="summary-row total">
          <span>Total</span>

          <span>
            ₹
            {order.items
              .reduce(
                (sum, item) =>
                  sum +
                  Number(item.price) *
                    item.quantity,
                0
              )
              .toFixed(2)}
          </span>
        </div>
      </div>

      <div className="delivery-details">
        <h2>Delivery Details</h2>

        <p>
          <strong>Name:</strong>{' '}
          {order.customer_name}
        </p>

        <p>
          <strong>Address:</strong>{' '}
          {order.address}
        </p>

        <p>
          <strong>Phone:</strong>{' '}
          {order.phone}
        </p>
      </div>
    </div>
  );
}

export default OrderTracking;