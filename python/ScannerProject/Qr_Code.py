import qrcode 
# OR TO GIVE ANY SHORT-NAME TO SAVE TO LIBRARY
# HERE DO LIKE THIS {import qrcode as qr} -> SO, WHENEVER YOU NEED 

# TAKING UPI ID AS A INPUT
upi_id = input("ENTER UPI ID =")
# FORMAT OF PAYMENT URL ARE AS BELOW..
# upi://pay?pa=UPI_ID&pn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE

# DEFINING THE PAYMENT URL BASED ON THE UPI ID AND THE PAYMENT APP
# YOU CAN MODIFY THESE URLs BASED ON THE PAYMENT APPS YOU WANT TO SUPPORT

phonepe_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
patym_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
google_pay_url = f"upi://pay?pa={upi_id}&pn=Recipient%20Nam&mc=1234"

# CREATING QR-CODES FOR EACH PAYMENT APP , BY USING qrcode LIBRARY IN THAT WE HAVE make() TO CREATE QR_CODE
phonepe_qr = qrcode.make(phonepe_url)
patym_qr = qrcode.make(patym_url)
google_pay_qr = qrcode.make(google_pay_url)

# SAVE THE QR_CODE TO IMAGE FILE
phonepe_qr.save("phonepe_qr.png")
patym_qr.save("patym_qr.png")
google_pay_qr.save("google_pay_url.png")

# DISPLAY THE QR_CODE(YOU MAY NEED PIL/PILLOW LIBRARY) IN THAT WE NEED TO USE show() WHICH IS PILLOW/PIL LIBRARY

phonepe_qr.show()
patym_qr.show()
google_pay_qr.show()
