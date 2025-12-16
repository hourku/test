import requests
import configparser
import json
import random
import time
import ddddocr
import bs4
import smtplib
import email.mime.text
import email.header


# 登录
def login(username, passwprld, ocr):
    # 登录 url
    login_url = "https://qqvps.com/logining"
    # 验证码 url
    captcha_url = "https://qqvps.com/index/captcha"
    # 获取 cookies
    cookies = requests.get(login_url).cookies
    while True:
        # 获取验证码
        captcha = requests.get(captcha_url, cookies=cookies)
        # 识别二维码
        code = ocr.classification(captcha.content)
        # 登录时用到的表单数据
        form_data = {
            "email": username,
            "pass": passwprld,
            "code": code
        }
        # 登录
        msg = json.loads(requests.post(login_url, data=form_data, cookies=cookies).text)
        if msg.get("code") == 200:
            print(username + ":", msg.get("msg"))
            break
        print(username + ":", msg.get("msg"))
    cookie = ""
    for name, value in cookies.items():
        cookie += "{0}={1};".format(name, value)
    return cookie


# 签到
def sign_in(cookie):
    # 签到 url
    sign_in_url = "https://qqvps.com/user/sign_in/"
    headers = {"cookie": cookie}
    # 签到
    return requests.post(sign_in_url, headers=headers).text


# 获取积分
def integral(cookie):
    integral_url = "https://qqvps.com/user/index"
    headers = {"cookie": cookie}
    integral_html = requests.get(integral_url, headers=headers).text
    soup = bs4.BeautifulSoup(integral_html, "lxml")
    return soup.select(".layui-col-md6")[1].span.text


# 交易物品
def coupon(cookie):
    coupon_url = "https://qqvps.com/coupon/get/?id=71"
    headers = {"cookie": cookie}
    return requests.get(coupon_url, headers=headers).text


# 此函数通过使用smtplib实现发送邮件
def send_email_by_smtp(message_subject, message_context):
    # 用于发送邮件的邮箱。修改成自己的邮箱
    sender_email_address = "awer0201@outlook.com"
    # 用于发送邮件的邮箱的密码。修改成自己的邮箱的密码
    sender_email_password = "axwlwwxojtqropmq"
    # 用于发送邮件的邮箱的smtp服务器，也可以直接是IP地址
    # 修改成自己邮箱的sntp服务器地址；qq邮箱不需要修改此值
    smtp_server_host = "smtp-mail.outlook.com"
    # 修改成自己邮箱的sntp服务器监听的端口；qq邮箱不需要修改此值
    smtp_server_port = 587
    # 要发往的邮箱
    receiver_email = "360685370@qq.com"
    # 要发送的邮件主题
    # message_subject = "qqvps主机数量"
    # 要发送的邮件内容
    # message_context = "这是一封通过Python smtp发送的测试邮件..."
    # 邮件对象，用于构建邮件
    message = email.mime.text.MIMEText(message_context, 'plain')
    # 设置发件人（声称的）
    message["From"] = email.header.Header(sender_email_address)
    # 设置收件人（声称的）
    message["To"] = email.header.Header(receiver_email)
    # 设置邮件主题
    message["Subject"] = email.header.Header(message_subject)
    # 连接smtp服务器。如果没有使用SSL，将SMTP_SSL()改成SMTP()即可其他都不需要做改动
    email_client = smtplib.SMTP(smtp_server_host, smtp_server_port)
    email_client.ehlo()
    email_client.starttls()
    try:
        # 验证邮箱及密码是否正确
        email_client.login(sender_email_address, sender_email_password)
        # 发送邮件
        email_client.sendmail(sender_email_address, receiver_email, message.as_string())
        return True
    except Exception as e:
        print(e)
        return False
    finally:
        # 关闭连接
        email_client.quit()


if __name__ == "__main__":
    # 菜单
    print()
    print()
    print("=-=-=-=-=ppvps脚本=-=-=-=-=")
    print()
    print("      1  更新cookie")
    print()
    print("      2  自动签到")
    print()
    menu_id = input("请输入要执行的操作：")
    # 读取数据
    data_path = "D:/Program Files/脚本/code/config.ini"
    cf = configparser.ConfigParser()
    cf.optionxform = str
    cf.read(data_path)
    # 实例化二维码识别工具
    ocr = ddddocr.DdddOcr(show_ad=False)
    name_list = cf.options("cookies")
    random.shuffle(name_list)
    for username in name_list:
        cookie = cf.get("cookies", username)
        # 更新cookie
        if menu_id == "1":
            if len(sign_in(cookie)) > 50:
                cookie = login(username, "360685370jwJW", ocr)
                cf.set("cookies", username, cookie)
                cf.write(open(data_path, "w"))
                print(username + ":", "cookie已更新")
            else:
                print(username + ":", "cookie未失效")
        # 自动签到
        elif menu_id == "2":
            # 登录
            msg = sign_in(cookie)
            # 重新登录
            if len(msg) > 50:
                cookie = login(username, "360685370jwJW", ocr)
                cf.set("cookies", username, cookie)
                cf.write(open(data_path, "w"))
                msg = sign_in(cookie)
            # 打印信息
            integral_num = integral(cookie)
            print(username + ":", json.loads(msg).get("msg") + ",", "当前积分" + integral_num)
            # 输送
            # if int(integral_num) > 19:
            #     coupon_json = json.loads(coupon(cookie))
            #     print(username + ":", coupon_json.get("key"), coupon_json.get("msg"))
            if json.loads(msg).get("msg") == "今日已签到":
                continue
            time.sleep(random.randint(180, 240))
        # 退出
        else:
            break
    # 发邮件
    # while True:
    #     if send_email_by_smtp("qqvps自动签到成功", ""):
    #         break
    input("请按任意键继续. . .")
