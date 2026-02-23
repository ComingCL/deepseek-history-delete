# 说明
- 由于目前deepseek官方并未推出批量删除历史记录的功能，此脚本帮助你清除deepseek中大量的历史记录

# 使用
- 找到main.py中HEADERS部分, 把下面两个改成你浏览器使用的, 即可清除所有的历史记录
```py
HEADERS = {
    "authority": "chat.deepseek.com",
    "cookie": "你的cookie(浏览器F12查看)",
    ...
}
```