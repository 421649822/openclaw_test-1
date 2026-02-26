#!/usr/bin/env python3

import smtplib
from email.mime.text import MIMEText
from email.header import Header
import ssl
import os
import datetime
from email_config import (
    SMTP_SERVER, SMTP_PORT,
    SENDER_EMAIL, SENDER_NAME,
    RECEIVER_EMAIL,
    AUTH_PASSWORD,
    EMAIL_SUBJECT
)

from email_config import RECIPIENTS

# 检查是否有今天的报告
report_file = f"/Users/jeff/clawd/reports/{datetime.date.today().strftime('%Y%m%d')}_report.txt"
if not os.path.exists(report_file):
    print(f"报告文件不存在: {report_file}")
    content = "今日未生成行业情报报告，请检查系统运行状态。"
else:
    # 读取报告内容
    with open(report_file, 'r', encoding='utf-8') as f:
        content = f.read()

# 创建邮件对象
message = MIMEText(content, 'plain', 'utf-8')
message['From'] = f"<{SENDER_EMAIL}>"
message['To'] = f"<{RECEIVER_EMAIL}>"
message['Subject'] = Header(EMAIL_SUBJECT, 'utf-8')

try:
    # 连接到 SMTP 服务器
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(SMTP_SERVER, SMTP_PORT, context=context) as server:
        server.set_debuglevel(1)
        
        # 身份验证
        server.login(SENDER_EMAIL, AUTH_PASSWORD)
        
        # 发送邮件给所有收件人
        for recipient in RECIPIENTS:
            # 创建新的邮件对象，避免修改原始消息
            msg = MIMEText(content, 'plain', 'utf-8')
            msg['From'] = f"<{SENDER_EMAIL}>"
            msg['To'] = f"<{recipient}>"
            msg['Subject'] = Header(EMAIL_SUBJECT, 'utf-8')
            
            # 尝试发送邮件，最多重试 3 次
            max_retries = 3
            retry_count = 0
            
            while retry_count < max_retries:
                try:
                    server.sendmail(SENDER_EMAIL, recipient, msg.as_string())
                    print(f'邮件发送成功给 {recipient}')
                    
                    # 记录发送时间
                    with open('/Users/jeff/clawd/logs/mail_sent.log', 'a', encoding='utf-8') as f:
                        f.write(f"Report sent to {recipient} at {datetime.datetime.now()}\n")
                    break
                except Exception as e:
                    retry_count += 1
                    print(f'邮件发送失败给 {recipient}，重试次数 {retry_count}/{max_retries}')
                    print(f'错误信息: {e}')
                    
                    # 记录错误信息
                    with open('/Users/jeff/clawd/logs/mail_error.log', 'a', encoding='utf-8') as f:
                        f.write(f"Failed to send report to {recipient} at {datetime.datetime.now()}: {str(e)}\n")
                        
                    if retry_count == max_retries:
                        print(f'邮件发送给 {recipient} 失败，已达到最大重试次数')
            
except Exception as e:
    print('SMTP 服务器连接失败')
    print(f'错误信息: {e}')
    
    # 记录错误信息
    with open('/Users/jeff/clawd/logs/mail_error.log', 'a', encoding='utf-8') as f:
        f.write(f"SMTP server connection failed at {datetime.datetime.now()}: {str(e)}\n")