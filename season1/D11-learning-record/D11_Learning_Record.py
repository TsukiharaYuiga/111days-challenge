import json

summary = {
    "小説": 0,
    "開発": 0,
    "書評": 0,
    "学習": 0
}

def add_record():
    try:
        records = load_records()
        
        date = input("学習日")
        if date.strip() == "":
            raise ValueError("学習日は空欄にできません")

        category = input("小説・開発・書評・学習の中から選んでください")
        if category.strip() =="" or category not in summary:
            raise ValueError("小説・開発・書評・学習の中から選んでください")

        title = input("本日の学習内容")
        if title.strip() == "":
            raise ValueError("学習内容を記載してください")

        minutes = input("学習時間")
        if minutes.strip() == "" or not (0 < int(minutes) <= 1440) or not isinstance(minutes, int):
            raise ValueError("学習時間は1~1440の間の数字を入力してください")

        studies = {
        "date": date,
        "category": category,
        "title": title,
        "minutes": minutes
        }

        records.append(studies)

        return records
        
        summary[category] += studies["minutes"]

    except:
        print("予期せぬエラーが発生しました")

def show_records():
    records = load_records()
    
    record = [item for item in records if isinstance(item, dict)]

    for i, d in enumerate(record):
        print(f"[{i}]", json.dumps(d, ensure_ascii=False))

def show_summary():
    print(summary)

def load_records():
    with open("records.json", "r", encoding="utf-8") as file:
        records = json.load(file)
    return records

def save_records():
    save_studies = add_record()
    with open("records.json", "r", encoding="utf-8") as file:
        records = json.load(file)
    records.append(save_studies)
    with open("records.json", "w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=4)

# def validate_input():


def main():
        
    print("=== 学習・制作記録アプリ === \
        1. 活動記録を追加 \
        2. 記録一覧を表示 \
        3. 活動時間を集計 \
        4. 終了")

    while True:
        option = input("番号を選択してください：")
        if option == "1" or option == "１":
            add_record()
        elif option == "2" or option == "２":
            show_records()
        elif option == "3" or option == "３":
            show_summary()
        elif option == "4" or option == "４":
            break
        else:
            print("1から4の数字を入力してください")
            continue

if __name__ == "__main__":
    main()