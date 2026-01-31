import qrcode
url = input("Enter your URL: \n")
path = "img/my_qr.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(path) 

print("✅ Done Sir!!") 