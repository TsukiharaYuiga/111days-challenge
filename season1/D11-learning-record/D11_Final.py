
import json
from datetime import date

FILE_NAME = "records.json"
CATEGORIES = ("小説", "開発", "書評", "学習")


# 記録内容の妥当性を確認
def validate_record(record):
    if not isinstance(record, dict):
        raise ValueError("記録の形式が不正です")

    day = record.get("date")
    if not isinstance(day, str) or date.fromisoformat(day).isoformat() != day:
        raise ValueError("日付はYYYY-MM-DD形式で入力してください")

    if record.get("category") not in CATEGORIES:
        raise ValueError("分類が不正です")

    title = record.get("title")
    if not isinstance(title, str) or not title.strip():
        raise ValueError("活動内容は必須です")

    minutes = record.get("minutes")
    if type(minutes) is not int or not 1 <= minutes <= 1440:
        raise ValueError("活動時間は1〜1440の整数です")


# JSONから記録を読み込む
def load_records():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            records = json.load(file)
    except FileNotFoundError:
        return []

    if not isinstance(records, list):
        raise ValueError("記録はリスト形式である必要があります")

    for record in records:
        validate_record(record)

    return records


# 記録をJSONに保存する
def save_records(records):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=4)


# 新しい記録を1件作成する
def add_record():
    record = {
        "date": input("活動日（YYYY-MM-DD）：").strip(),
        "category": input("分類（小説・開発・書評・学習）：").strip(),
        "title": input("活動内容：").strip(),
        "minutes": int(input("活動時間（分）："))
    }

    validate_record(record)
    return record


# 記録一覧を表示する
def show_records(records):
    if not records:
        print("記録がありません")

    for i, record in enumerate(records, 1):
        print(f"{i}. {record['date']} / {record['category']} / "
              f"{record['title']} / {record['minutes']}分")


# 活動時間を集計する
def show_summary(records):
    summary = {category: 0 for category in CATEGORIES}

    for record in records:
        summary[record["category"]] += record["minutes"]

    for category, minutes in summary.items():
        print(f"{category}：{minutes}分")

    print(f"合計：{sum(summary.values())}分")


# メイン処理
def main():
    try:
        records = load_records()
    except (ValueError, OSError) as e:
        print(f"読み込み失敗：{e}。上書きせず終了します。")
        return

    while True:
        print("\n=== 学習・制作記録アプリ ===")
        print("1. 活動記録を追加")
        print("2. 記録一覧を表示")
        print("3. 活動時間を集計")
        print("4. 終了")

        option = input("番号を選択してください：").strip()

        if option in ("1", "１"):
            try:
                record = add_record()
                new_records = records + [record]
                save_records(new_records)
                records = new_records
                print("保存しました")

            except ValueError as e:
                print(f"入力エラー：{e}")

            except OSError as e:
                print(f"保存失敗：{e}")
                return

        elif option in ("2", "２"):
            show_records(records)

        elif option in ("3", "３"):
            show_summary(records)

        elif option in ("4", "４"):
            break

        else:
            print("1から4の数字を入力してください")


if __name__ == "__main__":
    main()
