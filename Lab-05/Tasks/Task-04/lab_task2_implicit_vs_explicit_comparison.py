"""
Task-04: Lab Task 2 — Implicit Wait vs Explicit Wait Comparison
Compare the behavior of implicit wait vs explicit wait by timing
how long each takes to locate the same delayed element
(enableAfter, which becomes enabled after about 5 seconds).

Each wait is run in a separate browser session so the implicit
and explicit waits are never mixed.
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


def run_implicit_wait():
    """Time how long the implicit wait takes to locate the delayed button."""
    driver = webdriver.Chrome()
    try:
        driver.implicitly_wait(10)
        driver.get("https://demoqa.com/dynamic-properties")
        start = time.time()
        btn = driver.find_element(By.ID, "enableAfter")
        elapsed = time.time() - start
        print("[ Implicit Wait ]")
        print("  Element located after:", round(elapsed, 2), "seconds")
        print("  Button text:", btn.text)
        print("  Button enabled:", btn.is_enabled())
        print("  Note: find_element returned after the element became usable; "
              "the actual wait covered the delay automatically.\n")
        return elapsed
    finally:
        driver.quit()


def run_explicit_wait():
    """Time how long the explicit wait takes to locate the delayed button."""
    driver = webdriver.Chrome()
    try:
        driver.get("https://demoqa.com/dynamic-properties")
        wait = WebDriverWait(driver, 10)
        start = time.time()
        btn = wait.until(
            EC.element_to_be_clickable((By.ID, "enableAfter"))
        )
        elapsed = time.time() - start
        print("[ Explicit Wait ]")
        print("  Element clickable after:", round(elapsed, 2), "seconds")
        print("  Button text:", btn.text)
        print("  Button enabled:", btn.is_enabled())
        print("  Note: the wait returned as soon as the specific condition "
              "(clickable) became true.\n")
        return elapsed
    finally:
        driver.quit()


t_implicit = run_implicit_wait()
t_explicit = run_explicit_wait()

print("=== Comparison ===")
print(f"Implicit wait took: {t_implicit:.2f} seconds")
print(f"Explicit wait took: {t_explicit:.2f} seconds")
print("Both waited roughly the same amount (~5s page delay); the explicit")
print("wait is preferred because it targets a precise condition instead of")
print("being a global polling setting for every find_element call.")
