import qrcode

# Link que você quer transformar em QR Code
link = "http://wa.me/558897058759"

# Criando o QR Code
qr = qrcode.make(link)

# Salvando a imagem
qr.save("qrcode_whatsapp.png")

print("QR Code criado com sucesso!")