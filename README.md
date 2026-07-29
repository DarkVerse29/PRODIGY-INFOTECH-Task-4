# Automated Checkout Test

## Website
https://shoplane-by-lassie.netlify.app/

## Objective
Automate the checkout process of an e-commerce website using Selenium and Python.

## Tools Used
- Python
- Selenium
- unittest
- Microsoft Edge

## Test Scenario
1. Open the ShopLane website.
2. Open the first product.
3. Verify the product details page.
4. Add the product to the cart.
5. Verify the cart badge count increases.
6. Open the cart page.
7. Verify the cart page is displayed.
8. Click the **Place Order** button.
9. Verify that the **Order Placed Successfully** page is displayed.

## How to Execute
1. Install Selenium:
   ```
   pip install selenium
   ```
2. Open `test_checkout.py` in Python IDLE.
3. Click **Run → Run Module (F5)**.
4. View the test results in the IDLE Shell.

## Expected Output

```text
Ran 1 test

OK
```

## Conclusion
The checkout flow was successfully automated. The script verified product selection, cart functionality, checkout navigation, and successful order placement.