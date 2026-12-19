import qrcode

user_input = input('Enter the text or url: ').strip()
if not user_input:
    print('Input cannot be empty')
else:
    print(f"User :- {user_input}")
    img = qrcode.make(user_input)
    user_fileName = input('Enter the file name')
    img.save(f"{user_fileName}.png")
    print('Qr code generated successfully')
