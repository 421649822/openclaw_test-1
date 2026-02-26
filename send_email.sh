#!/bin/bash

# 天烨食品机械公司每日行业情报报告邮件发送脚本

# 配置参数
RECIPIENT="421649822@qq.com"
SUBJECT="天烨食品机械公司每日行业情报报告"
SEND_TIME="08:00"

# 检查是否有今天的报告
REPORT_FILE="/Users/jeff/clawd/reports/$(date +%Y%m%d)_report.txt"
if [ ! -f "$REPORT_FILE" ]; then
    echo "报告文件不存在: $REPORT_FILE"
    # 如果没有报告，尝试生成一份简单的通知
    echo "今日未生成行业情报报告，请检查系统运行状态。" | python3 -c '
import smtplib
from email.mime.text import MIMEText
from email.header import Header
import ssl
import sys

# 配置参数
smtp_server = "smtp.qq.com"
smtp_port = 465
sender = "421649822@qq.com"
receiver = "421649822@qq.com"
subject = "天烨食品机械公司每日行业情报报告"
password = "your_qq_email_password"  # 需要替换为你的 QQ 邮箱授权码

# 从标准输入读取内容
content = sys.stdin.read()

# 创建邮件对象
message = MIMEText(content, "plain", "utf-8")
message["From"] = Header(sender, "utf-8")
message["To"] = Header(receiver, "utf-8")
message["Subject"] = Header(subject, "utf-8")

try:
    # 连接到 SMTP 服务器
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as server:
        server.set_debuglevel(1)
        
        # 身份验证
        server.login(sender, password)
        
        # 发送邮件
        server.sendmail(sender, receiver, message.as_string())
        print("邮件发送成功")
        
        # 记录发送时间
        with open("/Users/jeff/clawd/logs/mail_sent.log", "a", encoding="utf-8") as f:
            import datetime
            f.write(f"Report sent to {receiver} at {datetime.datetime.now()}\n")
            
except Exception as e:
    print("邮件发送失败")
    print(f"错误信息: {e}")
    
    # 记录错误信息
    with open("/Users/jeff/clawd/logs/mail_error.log", "a", encoding="utf-8") as f:
        import datetime
        f.write(f"Failed to send report to {receiver} at {datetime.datetime.now()}: {str(e)}\n")
'
    exit 1
fi

# 发送邮件
python3 -c '
import smtplib
from email.mime.text import MIMEText
from email.header import Header
import ssl
import sys

# 配置参数
smtp_server = "smtp.qq.com"
smtp_port = 465
sender = "421649822@qq.com"
receiver = "421649822@qq.com"
subject = "天烨食品机械公司每日行业情报报告"
password = "your_qq_email_password"  # 需要替换为你的 QQ 邮箱授权码

# 读取报告内容
with open(sys.argv[1], "r", encoding="utf-8") as f:
    content = f.read()

# 创建邮件对象
message = MIMEText(content, "plain", "utf-8")
message["From"] = Header(sender, "utf-8")
message["To"] = Header(receiver, "utf-8")
message["Subject"] = Header(subject, "utf-8")

try:
    # 连接到 SMTP 服务器
    context = ssl.create_default_context()
    with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as server:
        server.set_debuglevel(1)
        
        # 身份验证
        server.login(sender, password)
        
        # 发送邮件
        server.sendmail(sender, receiver, message.as_string())
        print("邮件发送成功")
        
        # 记录发送时间
        with open("/Users/jeff/clawd/logs/mail_sent.log", "a", encoding="utf-8") as f:
            import datetime
            f.write(f"Report sent to {receiver} at {datetime.datetime.now()}\n")
            
except Exception as e:
    print("邮件发送失败")
    print(f"错误信息: {e}")
    
    # 记录错误信息
    with open("/Users/jeff/clawd/logs/mail_error.log", "a", encoding="utf-8") as f:
        import datetime
        f.write(f"Failed to send report to {receiver} at {datetime.datetime.now()}: {str(e)}\n")
' "$REPORT_FILE"