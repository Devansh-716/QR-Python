import qrcode
url = input("Enter your URL: \n")
path = "C:\\Users\\Devansh\\Desktop\\QR Generator\\QR\\img.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(path) 

print("✅ Done Sir!!") 