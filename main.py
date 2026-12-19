import qrcode

user_input = input('Enter the text or url: ').strip()
if not user_input:
    print('Input cannot be empty')
else:
    print(f"User :- {user_input}")
