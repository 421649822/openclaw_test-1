#!/usr/bin/env python3

import smtplib
from email.mime.text import MIMEText
from email.header import Header
import ssl
import sys

def test_qq_mail(authorization_code):
    """测试 QQ 邮箱的 SMTP 发送功能"""
    
    smtp_server = 'smtp.qq.com'
    smtp_port = 465
    sender = '421649822@qq.com'
    receiver = '421649822@qq.com'
    subject = 'QQ邮箱 SMTP 功能测试'
    content = '''
这是一封测试邮件，用于验证 QQ 邮箱的 SMTP 发送功能是否正常工作。

测试信息：
- 发送时间：2026年2月26日
- 发送服务器：smtp.qq.com:465
- 使用协议：SMTP_SSL

如果您收到这封邮件，说明 QQ 邮箱的 SMTP 功能配置成功。

您可以继续使用这个授权码进行邮件发送。
'''
    
    # 创建邮件对象
    message = MIMEText(content, 'plain', 'utf-8')
    message['From'] = f"<{sender}>"
    message['To'] = f"<{receiver}>"
    message['Subject'] = Header(subject, 'utf-8')
    
    try:
        print("正在连接到 SMTP 服务器...")
        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as server:
            server.set_debuglevel(1)
            
            print("正在进行身份验证...")
            server.login(sender, authorization_code)
            
            print("正在发送邮件...")
            server.sendmail(sender, receiver, message.as_string())
            
            print("邮件发送成功")
            return True
            
    except Exception as e:
        print(f"邮件发送失败：{e}")
        print(f"错误类型：{type(e).__name__}")
        return False

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("用法：python test_qq_mail.py <authorization_code>")
        print("请在 QQ 邮箱中获取授权码后再运行此测试脚本")
        sys.exit(1)
        
    auth_code = sys.argv[1]
    
    print("开始测试 QQ 邮箱 SMTP 功能...")
    success = test_qq_mail(auth_code)
    
    if success:
        print("\n✅ 测试成功！您现在可以使用这个授权码配置邮件发送功能")
    else:
        print("\n❌ 测试失败，请检查授权码和配置")