import { describe, it, expect, vi } from 'vitest';
import { render, screen } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';

import Cart from './Cart';

describe('Cart', () => {
  it('displays cart items and total', () => {
    const cart = [
      {
        id: 1,
        name: 'Chicken Burger',
        price: '249.00',
        image: 'burger.jpg',
        quantity: 2,
      },
    ];

    render(
      <BrowserRouter>
        <Cart
          cart={cart}
          setCart={vi.fn()}
        />
      </BrowserRouter>
    );

    expect(
      screen.getByText('Chicken Burger')
    ).toBeInTheDocument();

    expect(
      screen.getByText('₹498')
    ).toBeInTheDocument();
  });

  it('shows empty cart message', () => {
    render(
      <BrowserRouter>
        <Cart
          cart={[]}
          setCart={vi.fn()}
        />
      </BrowserRouter>
    );

    expect(
      screen.getByText('Your cart is empty')
    ).toBeInTheDocument();
  });
});