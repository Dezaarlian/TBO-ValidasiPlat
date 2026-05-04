from flask import Flask, request, jsonify
from flask_cors import CORS
import re

app = Flask(__name__)
# akses API Backend
CORS(app)

KODE_WILAYAH = {
    "A": "Banten", "B": "DKI Jakarta", "D": "Bandung", "E": "Cirebon", "F": "Bogor",
    "G": "Pekalongan", "H": "Semarang", "K": "Pati", "L": "Surabaya", "M": "Madura",
    "N": "Malang", "P": "Besuki", "R": "Banyumas", "S": "Bojonegoro", "T": "Kerawang",
    "AA": "Kedu", "AB": "DI Yogyakarta", "AD": "Surakarta", "AE": "Madiun", "AG": "Kediri",
    "BA": "Sumatra Barat", "BB": "Sumatra Utara", "BD": "Bengkulu", "BE": "Lampung",
    "BG": "Sumatra Selatan", "BH": "Jambi", "BK": "Sumatra Timur", "BL": "DI Aceh",
    "BM": "Riau", "BN": "Bangka", "CC": "Korps Konsul", "CD": "Korps Diplomatik",
    "DA": "Kalimantan Selatan", "DB": "Minahasa", "DD": "Sulawesi Selatan", "DE": "Maluku Selatan",
    "DG": "Maluku Utara", "DH": "Maluku Timur", "DK": "Bali", "DL": "Sangihe/Talaud",
    "DM": "Sulawesi Utara", "DN": "Sulawesi Tengah", "DR": "Lombok", "DS": "Papua",
    "EA": "Sumbawa", "EB": "Flores", "ED": "Sumba", "KB": "Kalimantan Barat",
    "KT": "Kalimantan Timur", "W": "Sidoarjo (Jatim)", "Z": "Sumedang (Jabar)"
}

def validasi_pelat_kendaraan(pelat):
    # Pola: (Prefix Valid), Spasi, 1-4 Angka, Spasi, 1-3 Huruf
    valid_prefixes = "|".join(KODE_WILAYAH.keys())
    pola = rf'^({valid_prefixes})\s[0-9]{{1,4}}\s[A-Z]{{1,3}}$'
    
    if re.match(pola, pelat):
        prefix = pelat.split(' ')[0]
        return True, KODE_WILAYAH.get(prefix)
    return False, None

@app.route('/api/validasi', methods=['POST'])
def validasi_endpoint():
    data = request.get_json()
    pelat_input = data.get('pelat', '').strip()
    
    status_valid, wilayah = validasi_pelat_kendaraan(pelat_input)
    
    if status_valid:
        keterangan = "Format sesuai dan wilayah terdaftar."
    else:
        keterangan = "Format salah atau kode wilayah tidak terdaftar di Indonesia."

    return jsonify({
        'pelat': pelat_input,
        'is_valid': status_valid,
        'keterangan': keterangan,
        'wilayah': wilayah
    })

if __name__ == '__main__':
    print("Mulai menjalankan server Python di http://127.0.0.1:5000")
    app.run(debug=True, port=5000)