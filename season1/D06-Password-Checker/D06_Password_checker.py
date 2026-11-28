symbol = ["!", "@", "#", "$", "%", "^", "&", "*"]
check_point = 0
break_point = 0
lower_check = 0
upper_check = 0
number_check = 0
symbol_check = 0

print("===パスワード強度チェッカー===")
password = input("パスワードを入力：")


if len(password) >= 12:
    check_point += 2
elif len(password) >= 8:
    check_point += 1
elif len(password) == 0:
    print("パスワードを入力してください。")
    break_point += 1

for i in password:
    if i.islower():
        lower_check += 1
    if i.isupper():
        upper_check += 1
    if i.isdigit():
        number_check += 1
    if i in symbol:
        symbol_check += 1
    if i.strip() == "":
        print("スペースを使用しないでください。")
        break_point += 1
        break
    
if lower_check >= 1:
    check_point += 1
if upper_check >= 1:
    check_point += 1
if number_check >= 1:
    check_point += 1
if symbol_check >= 1:
    check_point += 1

if break_point >= 1:
    print("判定に失敗しました。")
elif check_point >= 5:
    print("簡易評価：強い")
elif 4 >= check_point >=3:
    print("簡易評価：普通")
elif 2 >= check_point > 0:
    print("簡易評価：弱い")

if check_point >= 1 and break_point == 0:
    print("判定が完了しました。")
