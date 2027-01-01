def validate_record(record):
    # 辞書からデータを取り出す
    title = record["title"]
    status = record["status"]
    # 題名を検証する
    if not title.strip():
        return "題名を入力してください"
    if not len(title) <= 50:
        return "題名は50文字以内にしてください"
    # 進捗状態を検証する
    if not status in ["未着手", "学習中", "完了"]:
        return "進捗状態が正しくありません"
    # 検証結果を返す
    return None


def main():
    # 入力を受け取る
    title = input("題名：")
    status = input("進捗状態（未着手・学習中・完了）：")
    # 辞書にまとめる
    study_data = {
        "title" : title,
        "status" : status
    }
    # 検証関数を呼び出す
    error = validate_record(study_data)
    # 戻り値に応じて結果を表示する
    if error is None:
        print("\n登録可能です。")
        print(f"題名：{title}\n状態：{status}")
    else:
        print("\n登録できません")
        print(error)

if __name__ == "__main__":
    main()