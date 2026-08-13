import { describe, it, expect, vi, beforeEach } from 'vitest';
import { render, screen, waitFor } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';

import Menu from './Menu';
import * as api from '../services/api';

vi.mock('../services/api');

describe('Menu', () => {
  beforeEach(() => {
    vi.clearAllMocks();
  });

  it('displays menu items from the API', async () => {
    api.getMenu.mockResolvedValue({
      data: [
        {
          id: 1,
          name: 'Chicken Burger',
          description: 'Grilled chicken burger',
          price: '249.00',
          image: 'https://example.com/burger.jpg',
        },
        {
          id: 2,
          name: 'Margherita Pizza',
          description: 'Classic cheese pizza',
          price: '299.00',
          image: 'https://example.com/pizza.jpg',
        },
      ],
    });

    render(
      <BrowserRouter>
        <Menu cart={[]} setCart={vi.fn()} />
      </BrowserRouter>
    );

    expect(
      screen.getByText('Loading menu...')
    ).toBeInTheDocument();

    await waitFor(() => {
      expect(
        screen.getByText('Chicken Burger')
      ).toBeInTheDocument();
    });

    expect(
      screen.getByText('Margherita Pizza')
    ).toBeInTheDocument();

    expect(api.getMenu).toHaveBeenCalledTimes(1);
  });
});