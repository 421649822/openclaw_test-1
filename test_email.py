#!/usr/bin/env python3

import smtplib
from email.mime.text import MIMEText
from email.header import Header
import ssl

# 配置参数
smtp_server = 'smtp.qq.com'
smtp_port = 465
sender = '421649822@qq.com'
receiver = '421649822@qq.com'
subject = '天烨行业情报系统测试邮件'
content = '这是一份测试邮件，用于验证邮件发送功能是否正常工作。'
password = 'your_qq_email_password'  # 需要替换为你的 QQ 邮箱授权码

# 创建邮件对象
message = MIMEText(content, 'plain', 'utf-8')
message['From'] = Header(sender, 'utf-8')
message['To'] = Header(receiver, 'utf-8')
message['Subject'] = Header(subject, 'utf-8')

try:
    # 连接到 SMTP 服务器
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as server:
        server.set_debuglevel(1)
        
        # 身份验证
        server.login(sender, password)
        
        # 发送邮件
        server.sendmail(sender, receiver, message.as_string())
        print('邮件发送成功')
        
except Exception as e:
    print('邮件发送失败')
    print(f'错误信息: {e}')