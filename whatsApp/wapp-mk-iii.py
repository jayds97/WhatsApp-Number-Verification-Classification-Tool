#!/usr/bin/env python
# coding: utf-8

# In[1]:


# #!/usr/bin/env python
# # coding: utf-8

# import time
# import random
# import string
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.options import Options
# from webdriver_manager.chrome import ChromeDriverManager
# import pandas as pd
# from selenium.webdriver.common.keys import Keys
# import os

# # Function to get a random user-agent
# def get_random_user_agent():
#     user_agents = [
#         "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
#         "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.85 Safari/537.36",
#         "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.82 Safari/537.36"
#     ]
#     return random.choice(user_agents)

# # Set up options for the WebDriver
# options = Options()
# # options.add_argument("--headless")  # Run in headless mode
# options.add_argument("--no-sandbox")
# options.add_argument("--disable-dev-shm-usage")
# options.add_argument(f"user-agent={get_random_user_agent()}")

# # Initialize WebDriver
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# # Open WhatsApp Web
# driver.get("https://web.whatsapp.com")
# time.sleep(30)

# # Login step (user must scan the QR code)
# element_to_click3 = driver.find_element(By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[2]/div/div/div/div[2]/div[1]/div[1]/span').click()
# time.sleep(3)
# msg = driver.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[1]/div/div[1]/p').click()
# time.sleep(3)

# # Read CSV with mobile numbers and document IDs
# dx = pd.read_csv('/home/justdial/Documents/whatsApp/Paid_messenger_enabled_blank_11112024_pp_split.csv', sep='|')
# dx = dx.fillna('')
# mb_no = dx['mobile']
# dc_id = dx['docid']
# end = len(mb_no)

# # CSV to save results
# output_csv = 'whatsapp_check_results.csv'

# # Check if the last checked index exists (for resuming)
# last_checked_index_file = 'last_checked.txt'
# start_index = 200000
# if os.path.exists(last_checked_index_file):
#     with open(last_checked_index_file, 'r') as f:
#         start_index = int(f.read().strip())  # Read the last checked index

# # Open or create the results CSV file and write the header if it's empty
# if not os.path.exists(output_csv):
#     with open(output_csv, 'w') as f:
#         f.write('mobile,docid,result\n')

# # Iterate through the numbers and check each
# for i in range(start_index, end):
#     mobile_number = mb_no[i]
#     doc_id = dc_id[i]
#     if mobile_number:
#         print(f'counter= {i}, mobile_number= {mobile_number}')

#         try:
#             # Perform the necessary steps on WhatsApp Web to check the number
#             msg2 = driver.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[1]/div/div[1]/p')
#             time.sleep(2)
#             msg2.send_keys(mobile_number)
#             sbutt = driver.find_element(By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[2]/button/span').click()
#             time.sleep(2)
#             sbutt = driver.find_element(By.XPATH, '//*[@id="main"]/div[3]/div/div[2]/div[2]/div[3]/div/div/div[1]/div[1]/div[1]/div/div[1]/div/span[1]/span/a').click()
#             time.sleep(2)

#             # Get page source and check if it's a valid WhatsApp contact
#             data = driver.page_source
#             time.sleep(2)
#             if 'Chat with' in data:
#                 print('Valid')
#                 result = 'valid'
#             else:
#                 print('Invalid')
#                 result = 'invalid'

#             # Write result to CSV
#             with open(output_csv, 'a') as f:
#                 f.write(f'{mobile_number},{doc_id},{result}\n')

#             # Update the last checked index
#             with open(last_checked_index_file, 'w') as f:
#                 f.write(str(i + 1))  # Save the index of the next number to check

#         except Exception as e:
#             print(f"Error processing number {mobile_number}: {e}")
#             continue

#         # Optional: Clear the chat if necessary
#         try:
#             optbt = driver.find_element(By.XPATH, '//*[@id="main"]/header/div[3]/div/div[3]/div/div/span').click()
#             time.sleep(2)
#             clrbutt = driver.find_element(By.XPATH, '//*[@id="app"]/div/span[5]/div/ul/div/div/li[6]/div').click()
#             time.sleep(2)
#             okbut = driver.find_element(By.XPATH, '//*[@id="app"]/div/span[2]/div/div/div/div/div/div/div[2]/div/button[2]/div/div').click()
#             #time.sleep(2)
#         except Exception as e:
#             print(f"Error while clearing chat: {e}")
#             continue
#     else:
#         print('blank-mobile-no')

# # Close the browser after processing all numbers
# driver.quit()


# In[2]:


# #!/usr/bin/env python
# # coding: utf-8

# import time
# import random
# import string
# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from selenium.webdriver.common.by import By
# from selenium.webdriver.chrome.options import Options
# from webdriver_manager.chrome import ChromeDriverManager
# import pandas as pd
# from selenium.webdriver.common.keys import Keys
# import os
# import sys
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# # Function to get a random user-agent
# def get_random_user_agent():
#     user_agents = [
#         "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
#         "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.85 Safari/537.36",
#         "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.82 Safari/537.36"
#     ]
#     return random.choice(user_agents)

# # Set up options for the WebDriver
# options = Options()
# # options.add_argument("--headless")  # Run in headless mode
# options.add_argument("--no-sandbox")
# options.add_argument("--disable-dev-shm-usage")
# options.add_argument(f"user-agent={get_random_user_agent()}")

# # Initialize WebDriver
# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# # Open WhatsApp Web
# driver.get("https://web.whatsapp.com")

# # Wait for QR code to load (up to 30 seconds)
# WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[1]/div/div/div/div[2]/div[1]/div[1]/span')))

# # Login step (user must scan the QR code)
# element_to_click3 = driver.find_element(By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[1]/div/div/div/div[2]/div[1]/div[1]/span')
# element_to_click3.click()

# # Wait for the message input box to be clickable
# msg_input = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[1]/div/div[1]/p')))
# msg_input.click()

# # Read CSV with mobile numbers and document IDs
# dx = pd.read_csv('/home/justdial/Documents/whatsApp/Paid_messenger_enabled_blank_11112024_pp_split.csv', sep='|')
# dx = dx.fillna('')
# mb_no = dx['mobile']
# dc_id = dx['docid']
# end = len(mb_no)

# # CSV to save results
# output_csv = 'whatsapp_check_results.csv'

# # Check if the last checked index exists (for resuming)
# last_checked_index_file = 'last_checked.txt'
# start_index = 200000
# if os.path.exists(last_checked_index_file):
#     with open(last_checked_index_file, 'r') as f:
#         start_index = int(f.read().strip())  # Read the last checked index

# # Open or create the results CSV file and write the header if it's empty
# if not os.path.exists(output_csv):
#     with open(output_csv, 'w') as f:
#         f.write('mobile,docid,result\n')

# # Iterate through the numbers and check each
# for i in range(start_index, end):
#     mobile_number = mb_no[i]
#     doc_id = dc_id[i]
#     if mobile_number:
#         print(f'counter= {i}, mobile_number= {mobile_number}')

#         try:
#             # Perform the necessary steps on WhatsApp Web to check the number
#             msg2 = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[1]/div/div[1]/p')))
#             msg2.send_keys(mobile_number)
            
#             send_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[2]/button/span')))
#             send_button.click()
#             xxbutt = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/div[3]/div/div[2]/div[2]/div[3]/div/div/div[1]/div[1]/div[1]/div/div[1]/div/span[1]/span/a')))
#             xxbutt.click()
#             time.sleep(3)  # Small sleep just in case to ensure full page load
#             data = driver.page_source
            
#             if 'Chat with' in data:
#                 print('Valid')
#                 result = 'valid'
#             else:
#                 print('Invalid')
#                 result = 'invalid'

#             # Write result to CSV
#             with open(output_csv, 'a') as f:
#                 f.write(f'{mobile_number},{doc_id},{result}\n')

#             # Update the last checked index
#             with open(last_checked_index_file, 'w') as f:
#                 f.write(str(i + 1))  # Save the index of the next number to check

#         except Exception as e:
#             # Print error message and stop script
#             print(f"Error processing number {mobile_number}: {e}")
#             driver.quit()  # Close the browser
#             sys.exit("Exiting the script due to an error.")  # Stop the script immediately

#         # Optional: Clear the chat if necessary
#         try:
#             optbt = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/header/div[3]/div/div[3]/div/div/span')))
#             optbt.click()

#             clrbutt = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div/span[5]/div/ul/div/div/li[6]/div')))
#             clrbutt.click()

#             okbut = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div/span[2]/div/div/div/div/div/div/div[2]/div/button[2]/div/div')))
#             okbut.click()
#         except Exception as e:
#             print(f"Error while clearing chat: {e}")
#             driver.quit()  # Close the browser
#             sys.exit("Exiting the script due to an error.")  # Stop the script immediately
#     else:
#         print('blank-mobile-no')

# # Close the browser after processing all numbers
# driver.quit()


# In[3]:


#!/usr/bin/env python
# coding: utf-8

import time
import random
import string
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
from selenium.webdriver.common.keys import Keys
import os
import sys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Function to get a random user-agent
def get_random_user_agent():
    user_agents = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.85 Safari/537.36",
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.82 Safari/537.36"
    ]
    return random.choice(user_agents)

# Function to clear cookies and cache, then sleep for 5 minutes
def clear_cache_and_sleep(driver):
    print("Clearing cookies and cache...")
    # Clearing cookies
    driver.delete_all_cookies()
    
    # You can add code to clear browser cache here, but this is browser-specific
    driver.execute_script("window.localStorage.clear();")
    driver.execute_script("window.sessionStorage.clear();")
    
    # Sleep for 5 minutes (300 seconds)
    print("Sleeping for 5 minutes...")
    time.sleep(300)

# Set up options for the WebDriver
options = Options()
# options.add_argument("--headless")  # Run in headless mode
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument(f"user-agent={get_random_user_agent()}")

# Initialize WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Open WhatsApp Web
driver.get("https://web.whatsapp.com")

# Wait for QR code to load (up to 30 seconds)
WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[1]/div/div/div/div[2]/div[1]/div[1]/span')))

# Login step (user must scan the QR code)
element_to_click3 = driver.find_element(By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[1]/div/div/div/div[2]/div[1]/div[1]/span')
element_to_click3.click()

# Wait for the message input box to be clickable
msg_input = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[1]/div/div[1]/p')))
msg_input.click()

# Read CSV with mobile numbers and document IDs
dx = pd.read_csv('/home/justdial/Documents/whatsApp/Paid_messenger_enabled_blank_11112024_pp_split.csv', sep='|')
dx = dx.fillna('')
mb_no = dx['mobile']
dc_id = dx['docid']
end = len(mb_no)

# CSV to save results
output_csv = 'whatsapp_check_results.csv'

# Check if the last checked index exists (for resuming)
last_checked_index_file = 'last_checked.txt'
start_index = 200000
if os.path.exists(last_checked_index_file):
    with open(last_checked_index_file, 'r') as f:
        start_index = int(f.read().strip())  # Read the last checked index

# Open or create the results CSV file and write the header if it's empty
if not os.path.exists(output_csv):
    with open(output_csv, 'w') as f:
        f.write('mobile,docid,result\n')

# Iterate through the numbers and check each
counter = 0
for i in range(start_index, end):
    mobile_number = mb_no[i]
    doc_id = dc_id[i]
    if mobile_number:
        print(f'counter= {i}, mobile_number= {mobile_number}')

        try:
            # Perform the necessary steps on WhatsApp Web to check the number
            msg2 = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[1]/div/div[1]/p')))
            msg2.send_keys(mobile_number)
            
            send_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[2]/button/span')))
            send_button.click()
            xxbutt = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/div[3]/div/div[2]/div[2]/div[3]/div/div/div[1]/div[1]/div[1]/div/div[1]/div/span[1]/span/a')))
            xxbutt.click()
            time.sleep(3)  # Small sleep just in case to ensure full page load
            data = driver.page_source
            
            if 'Chat with' in data:
                print('Valid')
                result = 'valid'
            else:
                print('Invalid')
                result = 'invalid'

            # Write result to CSV
            with open(output_csv, 'a') as f:
                f.write(f'{mobile_number},{doc_id},{result}\n')

            # Update the last checked index
            with open(last_checked_index_file, 'w') as f:
                f.write(str(i + 1))  # Save the index of the next number to check

            # Check if it's time to clear cache and sleep (after every 1000 requests)
            counter += 1
            if counter % 10 == 0:
                clear_cache_and_sleep(driver)

        except Exception as e:
            # Print error message and stop script
            print(f"Error processing number {mobile_number}: {e}")
            driver.quit()  # Close the browser
            sys.exit("Exiting the script due to an error.")  # Stop the script immediately

        # Optional: Clear the chat if necessary
        try:
            optbt = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/header/div[3]/div/div[3]/div/div/span')))
            optbt.click()

            clrbutt = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div/span[5]/div/ul/div/div/li[6]/div')))
            clrbutt.click()

            okbut = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div/span[2]/div/div/div/div/div/div/div[2]/div/button[2]/div/div')))
            okbut.click()
        except Exception as e:
            print(f"Error while clearing chat: {e}")
            driver.quit()  # Close the browser
            sys.exit("Exiting the script due to an error.")  # Stop the script immediately
    else:
        print('blank-mobile-no')

# Close the browser after processing all numbers
driver.quit()

