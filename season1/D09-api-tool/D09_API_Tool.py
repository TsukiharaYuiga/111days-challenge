import json
from json import JSONDecodeError
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

print("=== 公開API情報取得ツール ===")
print("データを取得しています...\n")

url = "https://jsonplaceholder.typicode.com/todos/1"
raw_data = b""

try:
    with urlopen(url, timeout=5) as response:
        raw_data = response.read()

    data = json.loads(raw_data)

    status = "完了" if data["completed"] else "未完了"

    print(f"ID: {data['id']}")
    print(f"タイトル: {data['title']}")
    print(f"完了状態: {status}\n")
    print("取得完了")

except HTTPError as e:
    print(f"エラー: HTTPステータスエラーが発生しました ({e})")
except URLError as e:
    if isinstance(e.reason, TimeoutError):
        print("エラー: サーバーからの応答がタイムアウトしました。")
    else:
        print(f"エラー: 通信に失敗しました ({e.reason})")
except TimeoutError:
    print("エラー: サーバーからの応答がタイムアウトしました。")    
except JSONDecodeError as e:
    print(f"エラー: 応答が正しいJSON形式ではありませんでした ({e})")
    print("実際のレスポンス内容:",raw_data.decode("utf-8", errors="replace")[:200])
except Exception as e:
    print(f"予期せぬエラーが発生しました: {e}")