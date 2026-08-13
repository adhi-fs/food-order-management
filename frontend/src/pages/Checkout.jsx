import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { createOrder } from '../services/api';

function Checkout({ cart, setCart }) {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    customer_name: '',
    address: '',
    phone: '',
  });

  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const total = cart.reduce(
    (sum, item) =>
      sum + Number(item.price) * item.quantity,
    0
  );

  const handleChange = (event) => {
    setForm({
      ...form,
      [event.target.name]: event.target.value,
    });
  };

  const handleSubmit = async (event) => {
    event.preventDefault();
    setError('');

    if (cart.length === 0) {
      setError('Your cart is empty.');
      return;
    }

    if (
      !form.customer_name.trim() ||
      !form.address.trim() ||
      !form.phone.trim()
    ) {
      setError('Please fill in all delivery details.');
      return;
    }

    try {
      setLoading(true);

      const orderData = {
        ...form,
        items: cart.map((item) => ({
          menu_item_id: item.id,
          quantity: item.quantity,
        })),
      };

      const response = await createOrder(orderData);

      setCart([]);

      navigate(`/orders/${response.data.id}`);
    } catch (err) {
      setError(
        err.response?.data?.error ||
        'Unable to place your order.'
      );
    } finally {
      setLoading(false);
    }
  };

  if (cart.length === 0) {
    return (
      <div className="empty-cart">
        <h1>Your cart is empty</h1>
        <button onClick={() => navigate('/')}>
          Browse Menu
        </button>
      </div>
    );
  }

  return (
    <div className="checkout-page">
      <div className="checkout-form">
        <h1>Delivery Details</h1>

        {error && (
          <div className="error-message">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit}>
          <label>
            Name
            <input
              type="text"
              name="customer_name"
              value={form.customer_name}
              onChange={handleChange}
              placeholder="Enter your name"
            />
          </label>

          <label>
            Address
            <textarea
              name="address"
              value={form.address}
              onChange={handleChange}
              placeholder="Enter your delivery address"
              rows="4"
            />
          </label>

          <label>
            Phone
            <input
              type="tel"
              name="phone"
              value={form.phone}
              onChange={handleChange}
              placeholder="Enter your phone number"
            />
          </label>

          <button
            type="submit"
            disabled={loading}
          >
            {loading ? 'Placing Order...' : 'Place Order'}
          </button>
        </form>
      </div>

      <div className="checkout-summary">
        <h2>Order Summary</h2>

        {cart.map((item) => (
          <div
            className="summary-row"
            key={item.id}
          >
            <span>
              {item.name} × {item.quantity}
            </span>

            <span>
              ₹
              {(
                Number(item.price) *
                item.quantity
              ).toFixed(2)}
            </span>
          </div>
        ))}

        <hr />

        <div className="summary-row total">
          <span>Total</span>
          <span>₹{total.toFixed(2)}</span>
        </div>
      </div>
    </div>
  );
}

export default Checkout;