import time
import random
from selenium import webdriver
from selenium import webdriver
from selenium.webdriver.edge.service import Service

# Path to the Edge WebDriver
edge_driver_path = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'

# Create a service object
edge_service = Service(edge_driver_path)

# Declare browser object, using Edge WebDriver
browser = webdriver.Edge(edge_service)

# 问卷网址
url = 'https://www.wjx.cn/vm/QoLfa32.aspx'
browser.get(url)
time.sleep(1)  # 等待1秒

# 填性别
gender_choice = random.choice(["男", "女"])
if gender_choice == "男":
    money_amount = random.randint(1, 100)  # 男生填写100以下
else:
    money_amount = random.randint(201, 300)  # 女生填写200以上

gender_input = browser.find_element_by_xpath('//*[@id="div1"]/div[2]/label[text()="' + gender_choice + '"]')
time.sleep(0.5)
gender_input.click()

# 填年级
grade_input = browser.find_element_by_xpath('//*[@id="div2"]/div[2]/input')
grade_input.send_keys("大三")  # 示例填写大三，实际填写你需要的年级

# 填个性签名（生活费）
money_input = browser.find_element_by_xpath('//*[@id="div3"]/div[2]/input')
random_money = str(random.randint(1000, 3000))
money_input.send_keys(random_money)

# 第四题选项一占40%，另一个占60%
if random.random() < 0.4:
    option_input = browser.find_element_by_xpath('//*[@id="div4"]/div[2]/label[1]')
else:
    option_input = browser.find_element_by_xpath('//*[@id="div4"]/div[2]/label[2]')
time.sleep(0.5)
option_input.click()

# 第六题按实际填写，不需要脚本填写

# 第七题填是
yes_input = browser.find_element_by_xpath('//*[@id="div7"]/div[2]/label[1]')
time.sleep(0.5)
yes_input.click()

# 第八题偶尔到经常占比依次递减
frequency_choice = random.random()
if frequency_choice < 0.3:
    often_input = browser.find_element_by_xpath('//*[@id="div8"]/div[2]/label[1]')
elif frequency_choice < 0.7:
    sometimes_input = browser.find_element_by_xpath('//*[@id="div8"]/div[2]/label[2]')
else:
    rarely_input = browser.find_element_by_xpath('//*[@id="div8"]/div[2]/label[3]')
time.sleep(0.5)
option_input.click()

# 第九、第十、第十一、第十二题按实际填写，不需要脚本填写

# 第十三、十四题填无
for i in range(13, 15):
    no_input = browser.find_element_by_xpath(f'//*[@id="div{i}"]/div[2]/label[1]')
    time.sleep(0.5)
    no_input.click()

# 提交
submit = browser.find_element_by_class_name("btn-submit")
submit.click()

# 等待5秒，以便观察结果
time.sleep(5)
browser.quit()
