from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from time import sleep, time


# Setup Chrome driver
options = webdriver.ChromeOptions()
options.add_argument(r"--user-data-dir=C:\chrome_selenium")
options.add_experimental_option("detach", True)
options.add_argument("--disable-blink-features=AutomationControlled")
driver = webdriver.Chrome(options=options)

driver.get("https://orteil.dashnet.org/cookieclicker/")

# Wait for page to load
sleep(5)

# Handle initial popups (cookies consent does not have to be clicked, but language does)
print("Looking for language selection...")
try:
    # Select English language
    language_button = driver.find_element(By.ID, value="langSelect-EN")
    print("Found language button, clicking...")
    language_button.click()
    sleep(3) # more loading

    accept_cookies = driver.find_element(
        By.CSS_SELECTOR,
        ".cc_btn.cc_btn_accept_all"
    )

    accept_cookies.click()

except NoSuchElementException:
    print("Language selection not found")

# Wait for everything to settle
sleep(2)

# Find the big cookie to click
cookie_button = driver.find_element(By.ID, "bigCookie")

# Get all the items (products 0-17)
item_ids = [f"product{i}" for i in range(18)]

# Set timers
wait_time = 5
timeout = time() + wait_time # Check for purchases every 5 seconds
five_min = time() + 60 * 5 # Run for 5 minutes

# Loop
while True:
    # click in big cookie button
    cookie_button.click()

    # Every 5 seconds, try to buy the most expensive item we can afford
    if time() > timeout:
        try:
            # Get current cookie count
            cookies_str = driver.find_element(By.ID, "cookies")
            cookies_text = cookies_str.text

            # Extract number from text like "123 cookies"
            qtd_cookies = int(
                cookies_text.split()[0].replace(",", "")
            )


            # Find all available products in the store
            products = driver.find_elements(
                By.CSS_SELECTOR,
                "div[id^='product']"
            )


            # Find the most expensive item we can afford
            best_item = None
            for product in reversed(products): # Start from most expensive item, end of the list
                # Check if item is available and affordable (enabled class)
                if "enabled" in product.get_attribute("class"):
                    best_item = product
                    break


            # Buy the best item if found
            if best_item:
                best_item.click()
                print(f"Bought item: {best_item.get_attribute('id')}")


        except (NoSuchElementException, ValueError):
            print("Couldn't find cookies count or items")

        # Reset timer
        timeout = time() + wait_time

        #Stop after 5 minutes
        if time() > five_min:
            try:
                cookies_element = driver.find_element(by=By.ID, value="cookies")
                print(f"Final result: {cookies_element.text}")
            except NoSuchElementException:
                print("Couldn't get final cookie count")
            break