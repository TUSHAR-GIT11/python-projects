import qrcode as qr


print("enter the url")

url = input()

img = qr.make(url)

print("give a name to your url")
name = input()

img.save(name+".jpg")

print("your qr code generate successfully")