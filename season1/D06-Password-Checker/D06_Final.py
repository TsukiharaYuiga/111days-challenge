symbol = ["!", "@", "#", "$", "%", "^", "&", "*"]
check_point = 0
has_error = False
has_lower = False
has_upper = False
has_number = False
has_symbol = False

print("===パスワード強度チェッカー===")
password = input("パスワードを入力：")

if len(password) >= 12:
    check_point += 2
elif len(password) >= 8:
    check_point += 1
elif len(password) == 0:
    print("パスワードを入力してください。")
    has_error = True

if any(char.strip() == "" for char in password):
    print("スペースを使用しないでください。")
    has_error = True

for char in password:
    if "a" <= char <= "z":
        has_lower = True
    if "A" <= char <= "Z":
        has_upper = True
    if "0" <= char <= "9":
        has_number = True
    if char in symbol:
        has_symbol = True
    
if has_lower:
    check_point += 1
if has_upper:
    check_point += 1
if has_number:
    check_point += 1
if has_symbol:
    check_point += 1

if has_error:
    print("判定に失敗しました。")
elif check_point >= 5:
    print("簡易評価：強い")
elif 3 <= check_point <= 4:
    print("簡易評価：普通")
elif 0 <= check_point <= 2:
    print("簡易評価：弱い")

if check_point >= 0 and not has_error:
    print("判定が完了しました。")
