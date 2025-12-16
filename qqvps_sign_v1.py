# -*- coding: UTF-8 -*-
# pip3 install requests lxml beautifulsoup4 ddddocr my_fake_useragent
import json
import sys
import random
import time
import ddddocr
import smtplib
import requests
import bs4
import email.mime.text
import email.header
import my_fake_useragent


# 登录
def login(username, passwprld, info, ocr):
    # 登录 url
    login_url = "https://qqvps.com/logining"
    # 验证码 url
    captcha_url = "https://qqvps.com/index/captcha"
    # 获取 cookies
    cookies = requests.get(url=login_url, headers=info.headers, proxies=info.proxies, timeout=7).cookies
    while True:
        # 获取验证码
        captcha = requests.get(url=captcha_url, headers=info.headers, proxies=info.proxies,
                               cookies=cookies, timeout=7)
        # 识别二维码
        code = ocr.classification(captcha.content)
        # 登录时用到的表单数据
        form_data = {
            "email": username,
            "pass": passwprld,
            "code": code
        }
        # 登录
        response = requests.post(url=login_url, headers=info.headers, proxies=info.proxies,
                                 data=form_data, cookies=cookies, timeout=7)
        msg = json.loads(response.text)
        if msg.get("code") == 200:
            print(username + ":", msg.get("msg"))
            break
        print(username + ":", msg.get("msg"))
    return cookies


# 签到
def sign_in(info, cookies):
    # 签到 url
    sign_in_url = "https://qqvps.com/user/sign_in/"
    # 签到
    return requests.post(url=sign_in_url, headers=info.headers, proxies=info.proxies, cookies=cookies, timeout=7).text


# 获取积分
def integral(info, cookies):
    integral_url = "https://qqvps.com/user/index"
    integral_html = requests.get(url=integral_url, headers=info.headers, proxies=info.proxies,
                                 cookies=cookies, timeout=7).text
    soup = bs4.BeautifulSoup(integral_html, "lxml")
    return soup.select(".layui-col-md6")[1].span.text


# 交易物品
def coupon(info, cookies):
    coupon_url = "https://qqvps.com/coupon/get/?id=71"
    return requests.get(url=coupon_url, headers=info.headers, proxies=info.proxies, cookies=cookies, timeout=7).text


# 伪装
class proxy_info(object):
    def __init__(self):
        self.headers = {}
        self.proxies = {}
        self.headers_opt()
        self.proxies_opt()

    # 伪装请求头
    def headers_opt(self):
        ua = my_fake_useragent.UserAgent(family='chrome')
        res = ua.random()
        self.headers = {"User-Agent": res}

    # 代理
    def proxies_opt(self):
        while True:
            proxypool_url = 'http://127.0.0.1:5555/random'
            proxy = requests.get(url=proxypool_url).text.strip()
            print(proxy)
            url = "https://ip.useragentinfo.com/json?ip=" + proxy.split(":")[0]
            response = requests.get(url=url)
            my_json = json.loads(response.text)
            print(my_json['country'], my_json['province'], my_json['city'], my_json['isp'])
            if my_json['isp'] == "":
                break
        proxies = {'https': proxy}
        if self.proxies_test:
            self.proxies = proxies
        else:
            self.proxies_opt()

    def proxies_test(self):
        url = "https://qqvps.com/"
        try:
            response = requests.get(url=url, header=self.headers, proxies=self.proxies, timeout=3)
            if response.status_code == 200:
                return True
        except Exception as e:
            print(e)
            return False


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


def all_opt(username, password, info, ocr):
    try:
        # 登录
        cookies = login(username, password, info, ocr)
        # 签到
        print(username + ":", json.loads(sign_in(info, cookies)).get("msg"))
        # 交易
        integral_num = integral(info, cookies)
        # if int(integral_num) > 19:
        #     print(username + ":", json.loads(coupon(info, cookies)).get("msg"))
        #     integral_num = str(int(integral_num) - 20)
        time.sleep(random.randint(60, 180))
        return integral_num
    except Exception as e:
        print(e)
        info.proxies_opt()
        return all_opt(username, password, info, ocr)


def name_list():
    name_list = []
    name_list.append("isdfmjj@outlook.com")
    name_list.append("start8462@outlook.com")
    name_list.append("zhanghuilu1@outlook.com")
    name_list.append("time800604@outlook.com")
    name_list.append("kong12451@outlook.com")
    name_list.append("goto181@outlook.com")
    name_list.append("iiiide@outlook.com")
    name_list.append("LiXiang11949@outlook.com")
    name_list.append("Cikaj1@outlook.com")
    name_list.append("okfree89@outlook.com")
    random.shuffle(name_list)
    return name_list


if __name__ == "__main__":
    # 实例化二维码识别工具
    ocr = ddddocr.DdddOcr(show_ad=False)
    # 实例化代理
    info = proxy_info()
    txt = ""
    # 更新日志
    log_path = "/root/code/debug.log"
    open(log_path, "w").close()
    for username in name_list():
        # 日志
        stdout_backup = sys.stdout
        log_file = open(log_path, "a")
        sys.stdout = log_file
        try:
            # 登录密码
            password = "360685370jwJW"
            # 签到
            txt += username + "已签到，当前积分" + all_opt(username, password, info, ocr) + "\r\n"
        except Exception as e:
            print(e)
        finally:
            # 关闭日志
            log_file.close()
            sys.stdout = stdout_backup
    # 发邮件
    while True:
        if send_email_by_smtp("qqvps自动签到成功", txt):
            break
    print("stop")
