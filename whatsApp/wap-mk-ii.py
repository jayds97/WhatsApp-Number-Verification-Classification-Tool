#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import time
import random
import csv
import os
import pickle
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

# Avoid bot detection - Static User-Agent
def get_random_user_agent():
    user_agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.85 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.82 Safari/537.36"
    ]
    return random.choice(user_agents)

# Chrome options setup including user-agent
def get_whatsapp_driver():
    options = Options()
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument(f"user-agent={get_random_user_agent()}")
    options.add_argument("--disable-extensions")  # Disable extensions
    options.add_argument("--start-maximized")
    options.add_argument("--disable-notifications")
    options.add_argument("window-size=1200x600")  # Mimic standard browser window size

    # Create a WebDriver instance
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    return driver
def deletechat(driver):
    
    time.sleep(1)
    try:
        element_to_click1 = driver.find_element(By.XPATH, '//*[@id="main"]/header/div[3]/div/div[3]/div/div/span')
        if element_to_click1.is_displayed()== True:
            element_to_click1.click()
        else:
            time.sleep(3)
            element_to_click1.click()
            
        time.sleep(1)
        element_to_click2 = driver.find_element(By.XPATH, '//*[@id="app"]/div/span[4]/div/ul/div/div/li[7]/div')
        if element_to_click2.is_displayed() == True: 
            element_to_click2.click()
        else:
            time.sleep(3)
            element_to_click2.click() 
        time.sleep(1)
        element_to_click3 = driver.find_element(By.XPATH, '//*[@id="app"]/div/span[2]/div/div/div/div/div/div/div[3]/div/button[2]/div/div')
        if element_to_click3.is_displayed()==True:
            element_to_click3.click()
        else: 
            time.sleep(3)
            element_to_click3.click()
        time.sleep(1)
        
    except Exception:
          pass
        
        



def save_cookies(driver, file_name):
    """Save cookies after logging in"""
    pickle.dump(driver.get_cookies(), open(file_name, "wb"))

def load_cookies(driver, file_name):
    """Load cookies to persist session"""
    cookies = pickle.load(open(file_name, "rb"))
    for cookie in cookies:
        driver.add_cookie(cookie)

def clear_cache_and_cookies(driver):
    """Clear cache and cookies using DevTools"""
    driver.execute_cdp_cmd('Network.clearBrowserCache', {})  # Clear cache
    driver.execute_cdp_cmd('Network.clearBrowserCookies', {})  # Clear cookies

def check_number_on_whatsapp(driver, phone_number):
    # Checking if a phone number is valid on WhatsApp by constructing a URL
    url = f"https://web.whatsapp.com/send?phone={phone_number}"
    driver.get(url)
    time.sleep(5)  # Allow the page to load

    page_source = driver.page_source
    if 'url is invalid' in page_source:
        return 'Invalid'
    else:
        return 'Valid'    

def write_output(output_file, mobile, docid, tag):
    # Append the result to the output CSV file
    with open(output_file, mode='a', newline='') as file:
        writer = csv.writer(file, delimiter='|')  # Specify pipe delimiter
        writer.writerow([mobile, docid, tag])

def read_last_processed_number(output_file):
    # Read the last processed phone number from the output file
    if os.path.exists(output_file):
        with open(output_file, mode='r') as file:
            rows = list(csv.reader(file, delimiter='|'))  # Specify pipe delimiter
            if rows:
                return rows[-1][0]  # Return the last phone number from the output file
    return None  # Return None if the file doesn't exist or is empty

def read_phone_numbers(input_file, last_processed):
    # Read phone numbers from the input CSV, starting from the last processed one
    phone_numbers = []
    doc_ids = []
    
    with open(input_file, mode='r') as file:
        reader = csv.DictReader(file, delimiter='|')  # Specify pipe delimiter
        
        # Ensure the headers exist (mobile and docid)
        if 'mobile' not in reader.fieldnames or 'docid' not in reader.fieldnames:
            raise ValueError("Headers 'mobile' or 'docid' not found in input file.")
        
        for row in reader:
            phone_numbers.append(row['mobile'])
            doc_ids.append(row['docid'])
    
    # Starting from the last processed number
    start_index = 0
    if last_processed:
        for i, number in enumerate(phone_numbers):
            if number == last_processed:
                start_index = i + 1
                break

    return list(zip(phone_numbers[start_index:], doc_ids[start_index:]))

def check_multiple_numbers(driver, input_file, output_file, clear_every=100):
    last_processed = read_last_processed_number(output_file)
    phone_numbers_and_docs = read_phone_numbers(input_file, last_processed)

    request_counter = 0  # Initialize counter to track the number of requests

    for mobile, docid in phone_numbers_and_docs:
        print(f"Checking {mobile}...")
        is_on_whatsapp = check_number_on_whatsapp(driver, mobile)
        if is_on_whatsapp == 'Valid':
            tag = 'Valid'
        else:
            tag = 'Invalid'

        write_output(output_file, mobile, docid, tag)

        # Increment the request counter
        request_counter += 1

        # Every 100 requests, clear the cookies
        if request_counter >= clear_every:
            print("Clearing cookies and cache after 100 requests...")
            clear_cache_and_cookies(driver)
            deletechat(driver)
            request_counter = 0  # Reset the counter after clearing cookies

        time.sleep(random.uniform(2, 5))  # Optional random delay to mimic human behavior

if __name__ == "__main__":
    input_file = '/home/justdial/Documents/whatsApp/Paid_messenger_enabled_blank_11112024_pp_split.csv'  # Input CSV containing phone numbers and docid
    output_file = 'output.csv'  # Output CSV for results

    # Check if output CSV exists and create it if not
    if not os.path.exists(output_file):
        with open(output_file, mode='w', newline='') as file:
            writer = csv.writer(file, delimiter='|')  # Specify pipe delimiter
            writer.writerow(['mobile', 'docid', 'tag'])  # Write header for output CSV

    # Set up the driver
    driver = get_whatsapp_driver()

    # Wait for user to scan the QR code (if cookies are not saved)
    cookies_file = "whatsapp_cookies.pkl"
    if os.path.exists(cookies_file):
        driver.get("https://web.whatsapp.com/")
        
        load_cookies(driver, cookies_file)
        driver.refresh()
        print("Cookies loaded. Session restored.")
    else:
        driver.get("https://web.whatsapp.com/")
        print("Please scan the QR code within 30 seconds...")
        time.sleep(30)
        save_cookies(driver, cookies_file)  # Save cookies for future sessions

    # Now check if the numbers are on WhatsApp
    check_multiple_numbers(driver, input_file, output_file)

    # Close the driver
    driver.quit()


# In[ ]:


9828043774

