#!/usr/bin/env python3
"""
Email Sender Script for Tianye Food Machinery Company

This script sends daily industry intelligence reports to the specified email address.
It supports sending reports from a file or directly from a string.
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.application import MIMEApplication
import os

def send_email(
    to_email,
    subject,
    body,
    attachment_path=None,
    sender_email="421649822@qq.com",
    sender_name="天烨食品机械公司",
    smtp_server="smtp.qq.com",
    smtp_port=465,
    smtp_password="nycoclmsdhhhbidd"
):
    """
    发送邮件

    Args:
        to_email: 收件人邮箱
        subject: 邮件主题
        body: 邮件内容
        attachment_path: 附件路径
        sender_email: 发件人邮箱
        sender_name: 发件人名称
        smtp_server: SMTP服务器地址
        smtp_port: SMTP服务器端口
        smtp_password: SMTP服务器密码（QQ邮箱为授权码）

    Returns:
        发送结果
    """
    try:
        # 创建邮件
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = to_email
        msg["Subject"] = subject

        # 添加邮件正文
        msg.attach(MIMEText(body, "plain", "utf-8"))

        # 添加附件
        if attachment_path and os.path.exists(attachment_path):
            with open(attachment_path, "rb") as file:
                part = MIMEApplication(file.read(), Name=os.path.basename(attachment_path))
                part["Content-Disposition"] = f'attachment; filename="{os.path.basename(attachment_path)}"'
                msg.attach(part)

        # 连接SMTP服务器
        server = smtplib.SMTP_SSL(smtp_server, smtp_port)
        server.login(sender_email, smtp_password)
        server.sendmail(sender_email, to_email, msg.as_string())
        server.quit()

        return True, "邮件发送成功"
    except Exception as e:
        return False, f"邮件发送失败: {e}"

def main():
    # 示例使用
    print("This is an example script for email-sender")
    
    # 发送测试邮件
    subject = "天烨食品机械公司每日行业情报报告"
    body = "这是一份测试邮件，请忽略。"
    attachment_path = "/Users/jeff/clawd/reports/20260226_report.txt"
    
    # 收件人列表
    recipients = [
        "421649822@qq.com",
        "2351797119@qq.com",
        "357870367@qq.com",
        "2355551292@qq.com",
        "2355551331@qq.com",
        "553422193@qq.com",
        "2355551308@qq.com",
        "13829756576@163.com"
    ]
    
    for recipient in recipients:
        success, message = send_email(
            recipient,
            subject,
            body,
            attachment_path
        )
        
        if success:
            print(f"✅ 邮件发送成功给 {recipient}")
        else:
            print(f"❌ 邮件发送失败给 {recipient}: {message}")

if __name__ == "__main__":
    main()
