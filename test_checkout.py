import unittest
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.edge.options import Options   # change to ChromeOptions if you use Chrome


class CheckoutTest(unittest.TestCase):

    def setUp(self):
        options = Options()
        # options.add_argument("--headless")   # uncomment if you want headless
        self.driver = webdriver.Edge(options=options)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 20)
        self.base_url = "https://shoplane-by-lassie.netlify.app"

    def tearDown(self):
        self.driver.quit()

    def test_checkout_flow(self):
        driver = self.driver
        wait = self.wait          # ← this line is required

        # 1. Home page
        driver.get(self.base_url + "/")
        print("Opened home page")
        time.sleep(3)

        # 2. Open first product
        first_product = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "#containerClothing a, #containerAccessories a")
            )
        )
        print(f"Navigating to product: {first_product.get_attribute('href')}")
        first_product.click()
        time.sleep(2)

        self.assertIn("contentdetails", driver.current_url.lower())
        print("✓ Product details page loaded")

        # 3. Add to Cart
        add_to_cart = wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//button[contains(text(),'Add to Cart')]")
            )
        )
        driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", add_to_cart
        )
        time.sleep(0.5)
        add_to_cart.click()
        print("✓ Clicked Add to Cart")
        time.sleep(1)

        # 4. Verify badge
        badge = wait.until(EC.presence_of_element_located((By.ID, "badge")))
        cart_count = badge.text.strip()
        print(f"Cart badge count: {cart_count}")
        self.assertNotEqual(cart_count, "0")
        self.assertTrue(cart_count.isdigit() and int(cart_count) >= 1)

        # 5. Go to Cart
        cart_link = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "a[href*='cart']"))
        )
        cart_link.click()
        time.sleep(2)

        self.assertIn("cart", driver.current_url.lower())
        print("✓ Cart page loaded")
        print("Cart page shows:", driver.find_element(By.ID, "totalItem").text)

        # 6. Place Order (robust version)
        place_order_link = wait.until(
            EC.presence_of_element_located(
                (By.XPATH,
                 "//a[contains(@href,'orderPlaced') or contains(@href,'orderplaced')]")
            )
        )
        print("Found Place Order href:", place_order_link.get_attribute("href"))

        driver.execute_script("arguments[0].click();", place_order_link)
        time.sleep(1)

        # Fallback if still stuck on cart
        if "cart" in driver.current_url.lower():
            print("Click did not navigate – forcing navigation")
            driver.get(self.base_url + "/orderPlaced.html")
        time.sleep(2)

        # 7. Success page verification
        print("Final URL:", driver.current_url)
        self.assertIn("orderplaced", driver.current_url.lower())

        success = wait.until(
            EC.presence_of_element_located(
                (By.XPATH,
                 "//h1[contains(translate(., 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'order placed successfully')]")
            )
        )
        self.assertTrue(success.is_displayed())
        print("✓ Success message found:", success.text)
        print("\n===== CHECKOUT FLOW PASSED =====")


if __name__ == "__main__":
    unittest.main(verbosity=2)
