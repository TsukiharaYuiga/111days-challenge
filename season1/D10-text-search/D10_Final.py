try:   
    filename = input("検索対象のファイル名：")
    search_word = input("検索語を入力してください：")

    if search_word.strip() == "":
        raise ValueError

    line_number = 0
    count = 0

    with open(filename, "r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            if search_word.lower() in line.lower():
                print(f"{line_number}行目: {line.strip()}")
                count += 1

        print(f"検索結果は{count}件です")

    if line_number == 0:
        print("ファイルが空です")
    
except UnicodeDecodeError:
    print("UTF-8形式でファイルを読み込めませんでした。")
except ValueError:
    print("検索語が入力されていません")
except FileNotFoundError:
    print("指定したファイルが見つかりません。")