import io
import requests
import qrcode
from PIL import Image, ImageDraw

URL_TUJUAN = "https://jamils80.github.io/spmb-smeksapur/"

# 1. Buat Ikon Antrian Layanan + Logo Sekolah (256x256)
size = 256
icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
draw = ImageDraw.Draw(icon)

# Bingkai putih luar & kotak dasar hijau emerald (#0F766E)
draw.rounded_rectangle([0, 0, 256, 256], radius=52, fill="#FFFFFF")
draw.rounded_rectangle([14, 14, 242, 242], radius=42, fill="#0F766E")

# Kartu tiket putih di tengah
draw.rounded_rectangle([54, 38, 202, 218], radius=18, fill="#FFFFFF")

# Lekukan tiket & garis potong perforasi
draw.ellipse([42, 114, 66, 138], fill="#0F766E")
draw.ellipse([190, 114, 214, 138], fill="#0F766E")
draw.line([74, 126, 182, 126], fill="#5EEAD4", width=4)

# Ikon 3 orang mengantre di bagian bawah tiket
people = [(94, 154, "#0D9488"), (128, 150, "#0F766E"), (162, 154, "#14B8A6")]
for cx, cy, color in people:
    draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=color)
    draw.pieslice([cx - 18, cy + 12, cx + 18, cy + 44], start=180, end=360, fill=color)

# Unduh Logo SMKN 1 Purwoasri dari Google Drive & sisipkan ke tiket
url_logo = "https://drive.google.com/uc?export=download&id=1KZZymSyz_c9hLLoV2Rcx5_VrabMre6Db"
resp = requests.get(url_logo, timeout=30)
logo = Image.open(io.BytesIO(resp.content)).convert("RGBA")
logo = logo.resize((64, 64), Image.Resampling.LANCZOS)
icon.paste(logo, (96, 50), logo)

# 2. Generate QR Code resolusi tinggi dengan Error Correction H (30%)
qr = qrcode.QRCode(
    version=4,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=24,
    border=3,
)
qr.add_data(URL_TUJUAN)
qr.make(fit=True)

qr_img = qr.make_image(fill_color="#0F766E", back_color="#FFFFFF").convert("RGBA")
qr_w, qr_h = qr_img.size

# 3. Tempel ikon Antrian SPMB di tengah QR Code (proporsi ~22% agar aman dipindai)
icon_size = int(qr_w * 0.22)
icon_resized = icon.resize((icon_size, icon_size), Image.Resampling.LANCZOS)
pos = ((qr_w - icon_size) // 2, (qr_h - icon_size) // 2)
qr_img.paste(icon_resized, pos, icon_resized)

# 4. Simpan hasil QR Code siap cetak
qr_img.save("QR-Antrian-SPMB-Smeksapur.png")
print("QR-Antrian-SPMB-Smeksapur.png berhasil dibuat!")
