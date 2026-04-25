import urllib.parse
import pyperclip

url = input("Встав посилання: ")

decoded_url = urllib.parse.unquote(url)

print("Декодоване посилання:")
print(decoded_url)

pyperclip.copy(decoded_url)
print("Скопійовано в буфер!")
