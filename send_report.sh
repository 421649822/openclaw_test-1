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
    echo "今日未生成行业情报报告，请检查系统运行状态。" | /usr/bin/mailx -v -s "$SUBJECT" "$RECIPIENT"
    exit 1
fi

# 发送邮件
/usr/bin/mailx -v -s "$SUBJECT" "$RECIPIENT" < "$REPORT_FILE"

if [ $? -eq 0 ]; then
    echo "邮件发送成功"
    # 记录发送时间
    echo "Report sent to $RECIPIENT at $(date)" >> /Users/jeff/clawd/logs/mail_sent.log
else
    echo "邮件发送失败"
    echo "Failed to send report to $RECIPIENT at $(date)" >> /Users/jeff/clawd/logs/mail_error.log
    exit 1
fi
