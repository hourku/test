# -*- coding: UTF-8 -*-
import smtplib
import email.mime.text
import email.header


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
    while True:
        if send_email_by_smtp("测试邮件", ""):
            break
