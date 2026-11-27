import qrcode as  qr
a=input("Enter the link or Any word to create a qr code of:")
img=qr.make(a)
img.save("qrcode.png")
print(img)
