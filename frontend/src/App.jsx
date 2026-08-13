import { useState } from 'react';
import {
  BrowserRouter,
  Routes,
  Route,
  Link,
} from 'react-router-dom';

import Menu from './pages/Menu';
import Cart from './pages/Cart';
import Checkout from './pages/Checkout';
import OrderTracking from './pages/OrderTracking';

function App() {
  const [cart, setCart] = useState([]);

  const cartCount = cart.reduce(
    (total, item) => total + item.quantity,
    0
  );

  return (
    <BrowserRouter>
      <nav className="navbar">
        <div className="nav-content">
          <Link to="/" className="brand">
            🍔 Foodie
          </Link>

          <Link to="/cart" className="cart-link">
            🛒 Cart
            <span className="cart-badge">
              {cartCount}
            </span>
          </Link>
        </div>
      </nav>

      <main className="container">
        <Routes>
          <Route
            path="/"
            element={
              <Menu
                cart={cart}
                setCart={setCart}
              />
            }
          />

          <Route
            path="/cart"
            element={
              <Cart
                cart={cart}
                setCart={setCart}
              />
            }
          />

          <Route
            path="/checkout"
            element={
              <Checkout
                cart={cart}
                setCart={setCart}
              />
            }
          />

          <Route
            path="/orders/:id"
            element={<OrderTracking />}
          />
        </Routes>
      </main>
    </BrowserRouter>
  );
}

export default App;