import requests
from bs4 import BeautifulSoup
import random

# 请求问卷页面
url = "https://www.wjx.cn/vm/QoLfa32.aspx"
response = requests.get(url)
html_content = response.text

# 解析 HTML 内容
soup = BeautifulSoup(html_content, 'html.parser')

# 构造表单数据
form_data = {}

# 第一题：投入百分比
form_data['q1'] = str(random.randint(10, 20))

# 第二题：性别
gender = "女"  # 假设填写女性
if gender == "男":
    form_data['q2'] = str(random.randint(0, 100))
else:
    form_data['q2'] = str(random.randint(200, 300))

# 第三题：生活费
form_data['q3'] = str(random.randint(1000, 3000))

# 第四题：选项一占比40%
random_number = random.random()
if random_number < 0.4:
    form_data['q4'] = "选项一"
else:
    form_data['q4'] = "选项二"

# 第六题：按实际填写
# 你可以在这里填写你的答案，或者使用机器学习模型来生成答案

# 第七题：是
form_data['q7'] = "是"

# 第八题：偶尔到经常
random_number = random.random()
if random_number < 0.4:
    form_data['q8'] = "经常"
elif random_number < 0.7:
    form_data['q8'] = "有时"
else:
    form_data['q8'] = "偶尔"

# 第十三、十四题：无
form_data['q13'] = "无"
form_data['q14'] = "无"

# 发送填写问卷的请求
submit_url = "https://www.wjx.cn/handler/processjq.ashx?submittype=1&curID=98219026&starttime=2024%2f6%2f3+17%3a29%3a14&rn=964956956.4179087&sdss=0&tempnewgd=0.3242794002047598"
response = requests.post(submit_url, data=form_data)

# 输出结果
print(response.text)