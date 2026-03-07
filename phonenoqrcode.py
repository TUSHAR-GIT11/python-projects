import qrcode as qr
print("Enter your phone number")

number = input()

print("Re-enter your phone number")

number1 = input()

if(number == number1):
    data = "tel:"+number  

    img = qr.make(data)


    print("enter your name")


    name = input()

    img.save(name + ".jpg")

    print("your phone number qr code generate successfully")

else:
    print("phone number doesn't match")