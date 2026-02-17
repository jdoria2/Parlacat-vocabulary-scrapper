from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from time import sleep
import math
import time
import pandas as pd

start = time.time()

vocab = {} #Dictionary to store the words
browser = webdriver.Firefox()
browser.get('https://parla.cat/')
browser.implicitly_wait(1)

# Login to ParlaCat.com
user_elem = browser.find_element(By.ID, 'username')
user_elem.send_keys('jpoleval@gmail.com')
password_elem = browser.find_element(By.ID, 'password')
password_elem.send_keys('Gc7mAJeV%nSAw3#')
password_elem.submit()
print('Logged in to parla.cat')
print('')
sleep(2)

# Navigate to the dictionary page
# words = 26706 # Number of the first word in the A2 course vocabulary's link
words = 33178 # Number of the first word in the A2 course vocabulary's link
link = ('https://parla.cat/mod/glossary/showentry.php?courseid=23&eid=' + str(words) + '&displayformat=dictionary') # B1 Link
#link = ('https://parla.cat/mod/glossary/showentry.php?courseid=22&eid=' + str(words) + '&displayformat=dictionary') # A2 Link
browser.get(link)

# Titles extraction
row_num = 1
col_num = 1
word_elems = browser.find_elements(By.CLASS_NAME, 'MsoNormal')

for i in range(0, len(word_elems), 2):
    vocab[word_elems[i].text] = []
    col_num += 1

del vocab['Imatge'], vocab['Traducció'], vocab['Ubicació']

# Loop through all the words in the course vocabulary
# 27943: Number of the last word in the course vocabulary's link
while words <= 33823:

    link = ('https://parla.cat/mod/glossary/showentry.php?courseid=23&eid=' + str(words) + '&displayformat=dictionary') # B1 Link
    browser.get(link)
    word_elems = browser.find_elements(By.CLASS_NAME, 'MsoNormal')
    upper_limit = len(word_elems)
    elem = 0
    print('Adding: ' + word_elems[1].text)

    while elem < upper_limit:

        if word_elems[elem].text in vocab.keys():
            vocab[word_elems[elem].text].append(word_elems[elem+1].text)
            #print('Posicion: ' + str(elem) + ' - Palabra: ' + word_elems[elem+1].text)
        col_num += 1
        elem += 1

    words += 1

df = pd.DataFrame(vocab)
print('It took : ' + str(start-end) + ' seconds to finish')
df.to_excel('Catalan Vocab B1.xlsx', index=False)
end = time.time()
