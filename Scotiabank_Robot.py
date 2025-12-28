from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
import time

marca_xpath = "//div[1]/div/div[@class=' css-1d8n9bt']"
modelo_xpath="//div[2]/div/div[@class=' css-1d8n9bt']"
anio_xpath = "//div[3]/div/div[@class=' css-1d8n9bt']"

marca_nombre="AUDI"
modelo_nombre="A3"
driver = webdriver.Chrome()
driver.get("https://cotizadorautoscotia.grupomok.com/")
time.sleep(8) 

option=driver.find_element(By.XPATH,marca_xpath)  
option.click()   
time.sleep(3)  
option2=driver.find_element(By.XPATH,"//*[text()='AUDI']")
driver.execute_script("arguments[0].scrollIntoView();", option2)
option2.click()
time.sleep(5) 
option=driver.find_element(By.XPATH,modelo_xpath)  
option.click()   
time.sleep(3)  
option2=driver.find_element(By.XPATH,"//*[text()='A3']")
driver.execute_script("arguments[0].scrollIntoView();", option2)
option2.click()

time.sleep(5) 
option=driver.find_element(By.XPATH,anio_xpath)  
option.click()   
time.sleep(3)  
option2=driver.find_element(By.XPATH,"//*[text()='2023']")
driver.execute_script("arguments[0].scrollIntoView();", option2)
option2.click()

wait = WebDriverWait(driver, 10)
element = wait.until(EC.element_to_be_clickable((By.NAME, "email")))    
email = driver.find_element(By.NAME, "email")
email.send_keys("nn@gmail.com")

wait = WebDriverWait(driver, 10)
element = wait.until(EC.element_to_be_clickable((By.NAME, "telefono")))    
telefono = driver.find_element(By.NAME, "telefono")
telefono.send_keys("999999999")

wait = WebDriverWait(driver, 10)
element = wait.until(EC.element_to_be_clickable((By.NAME, "names")))    
names = driver.find_element(By.NAME, "names")
names.send_keys("nn nn nn")

wait = WebDriverWait(driver, 10)
element = wait.until(EC.element_to_be_clickable((By.NAME, "nacimiento")))    
nacimiento = driver.find_element(By.NAME, "nacimiento")
nacimiento.send_keys("16")
nacimiento.send_keys("01")
nacimiento.send_keys("1990")

wait = WebDriverWait(driver, 10)
element = wait.until(EC.element_to_be_clickable((By.NAME, "rut")))    
rut = driver.find_element(By.NAME, "rut")
rut.send_keys("174343667")

checkinfo = driver.find_element(By.ID,"checkinfo")
driver.execute_script("arguments[0].checked = true;", checkinfo)

btn_cotizar = driver.find_element(By.CLASS_NAME, "boton-standar")
btn_cotizar.click()
time.sleep(20) 

driver.refresh() 
