try:   
    try:
        search_word = input("検索語を入力してください：")

        if search_word.strip() == "":
            raise ValueError

        count = 0

        with open("sample.txt", "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                if search_word.lower() in line.lower():
                    print(f"{line_number}行目: {line.strip()}")
                else:
                    count += 1
                
            if count == line_number:      
                print("検索結果は0件です")

    except NameError:
        print("ファイルが空です")
        
except ValueError:
    print("検索語が入力されていません")
except FileNotFoundError:
    print("指定したファイルが見つかりません。")