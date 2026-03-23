import time
import random
import string
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import os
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


options = Options()
# options.add_argument("--headless")  # Run in headless mode
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument(f"user-agent={get_random_user_agent()}")

# Initialize WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

# Open WhatsApp Web
driver.get("https://web.whatsapp.com")
driver.maximize_window()
time.sleep(10)
WebDriverWait(driver, 30).until(EC.presence_of_element_located((By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[1]/div/div/div/div[2]/div[1]/div[1]/span')))
# Login step (user must scan the QR code)
element_to_click3 = driver.find_element(By.XPATH, '//*[@id="pane-side"]/div[1]/div/div/div[1]/div/div/div/div[2]/div[1]/div[1]/span')
element_to_click3.click()



# Read the mobile numbers from CSV
dx = pd.read_csv('/home/justdial/Documents/p1_data.csv', sep='|')
dx['mobile'] = dx['mobile'].astype(int)

# Initialize the result column if it doesn't exist (to avoid overwriting old results)
if 'result' not in dx.columns:
    dx['result'] = None

# Load the output CSV (if it exists), to ensure previous results are not overwritten
output_csv = '/home/justdial/Documents/p1_data_updated.csv'

# If the output CSV already exists, read the previous results
if os.path.exists(output_csv):
    dx_updated = pd.read_csv(output_csv, sep='|')
    # Merge the data with previous results
    dx = pd.merge(dx, dx_updated[['mobile', 'result']], on='mobile', how='left', suffixes=('', '_previous'))
    # If there are existing results, make sure we don't overwrite them
    dx['result'] = dx['result'].fillna(dx['result_previous'])

# Initialize the progress tracking (last processed index)
progress_file = 'progress.txt'
if os.path.exists(progress_file):
    with open(progress_file, 'r') as f:
        start_index = int(f.read().strip())
else:
    start_index = 5000

mb = dx['mobile']
end = len(mb)

# Start from the last processed batch
for i in range(start_index, 50000, 50):
    batch = mb[i:i+50]
    batch_string = ', '.join(map(str, batch))
    print(batch_string)

    # Send the message
    msg2 = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[1]/div/div[1]/p')))
    msg2.send_keys(batch_string)
    send_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/footer/div[1]/div/span/div/div[2]/div[2]/button/span')))
    send_button.click()

    # Check if the message is valid by inspecting contacts
    for j, mobile_number in enumerate(batch, start=1):  # Use enumerate to get both index and mobile number
        print(j)
        click_butt = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, f'//*[@id="main"]/div[3]/div/div[2]/div[2]/div[3]/div/div/div[1]/div[1]/div[1]/div/div[1]/div/span[1]/span/a[{j}]')))
        click_butt.click()
        time.sleep(2)
        data = driver.page_source

        # Check if the contact is valid or invalid
        if 'Chat with' in data:
            print('Valid')
            result = 'valid'
        else:
            print('Invalid')
            result = 'invalid'

        # Only update the result if it's not already set (i.e., if it's still None)
        if pd.isna(dx.loc[dx['mobile'] == mobile_number, 'result']).any():
            dx.loc[dx['mobile'] == mobile_number, 'result'] = result

        # Append only the current result for the mobile number to the output CSV
        dx_to_save = dx[dx['mobile'] == mobile_number][['mobile', 'result']]
        
        dx_to_save.to_csv(output_csv, sep='|', index=False, mode='a', header=not os.path.exists(output_csv))
        print(f"Results saved for {mobile_number}. Current CSV updated.")

        # Save progress after each mobile number is processed (not after full batch)
        with open(progress_file, 'w') as f:
            f.write(str(i + j))

    # Clear the conversation
    optbt = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="main"]/header/div[3]/div/div[3]/div/div/span')))
    optbt.click()

    clrbutt = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div/span[5]/div/ul/div/div/li[6]/div')))
    clrbutt.click()

    okbut = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="app"]/div/span[2]/div/div/div/div/div/div/div[2]/div/button[2]/div/div')))
    okbut.click()

# After processing, print the final result
print("Processing complete. CSV file updated after each validation.")
#driver.quit()

