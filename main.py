import requests
import time
import json

# ================= 配置区域 =================
# Headers 来源于你提供的抓包数据
HEADERS = {
    "authority": "chat.deepseek.com",
    "accept": "*/*",
    "accept-language": "zh-CN,zh;q=0.9",
    "authorization": "你的认证(浏览器F12查看)",
    "content-type": "application/json",
    "cookie": "你的cookie(浏览器F12查看)",
    "origin": "https://chat.deepseek.com",
    "referer": "https://chat.deepseek.com/",
    "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
    "x-app-version": "20241129.1",
    "x-client-locale": "zh_CN",
    "x-client-platform": "web",
    "x-client-version": "1.7.0"
}

FETCH_URL = "https://chat.deepseek.com/api/v0/chat_session/fetch_page?lte_cursor.pinned=false"
DELETE_URL = "https://chat.deepseek.com/api/v0/chat_session/delete"


def fetch_sessions():
    """获取当前的会话列表"""
    try:
        response = requests.get(FETCH_URL, headers=HEADERS)
        if response.status_code == 200:
            data = response.json()
            # 提取 chat_sessions 列表
            sessions = data.get("data", {}).get("biz_data", {}).get("chat_sessions", [])
            return sessions
        else:
            print(f"获取列表失败: Status {response.status_code}")
            print(response.text)
            return []
    except Exception as e:
        print(f"获取列表发生异常: {e}")
        return []


def delete_session(session_id, title):
    """删除单个会话"""
    try:
        # 构造 Payload，根据 Content-Length: 58 推测是紧凑的 JSON
        payload = {"chat_session_id": session_id}

        response = requests.post(DELETE_URL, headers=HEADERS, json=payload)

        if response.status_code == 200:
            print(f"[成功] 删除: {title} ({session_id})")
            return True
        else:
            print(f"[失败] 删除 {title}: Status {response.status_code}")
            return False
    except Exception as e:
        print(f"[错误] 删除 {title} 异常: {e}")
        return False


def main():
    print("开始清理 DeepSeek 历史记录...")
    total_deleted = 0

    while True:
        # 1. 获取当前页面数据
        print("\n正在获取记录列表...")
        sessions = fetch_sessions()

        if not sessions:
            print("没有更多记录了，清理完成！")
            break

        print(f"当前批次获取到 {len(sessions)} 条记录")

        # 2. 遍历删除
        for session in sessions:
            s_id = session.get("id")
            s_title = session.get("title", "无标题")

            if s_id:
                success = delete_session(s_id, s_title)
                if success:
                    total_deleted += 1
                # 稍微延时，避免请求过快被封 IP
                time.sleep(0.5)

                # 3. 批次间休息
        time.sleep(1)

    print(f"\n========================================")
    print(f"所有任务结束，共删除 {total_deleted} 条记录。")


if __name__ == "__main__":
    main()