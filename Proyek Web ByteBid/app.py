from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Rute Halaman Utama (Landing Page)
@app.route('/')
def home():
    return render_template('index.html')

# Rute Halaman Register
@app.route('/register')
def register():
    return render_template('register.html')

# Rute Halaman Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Saat ini kita arahkan langsung ke halaman lelang jika tombol ditekan
        return redirect(url_for('lelang'))
    return render_template('login.html')

# Rute Halaman Daftar Lelang
@app.route('/lelang')
def lelang():
    return render_template('lelang.html')

# Rute Halaman Cara Kerja
@app.route('/cara-kerja')
def cara_kerja():
    return render_template('cara_kerja.html')

if __name__ == '__main__':
    app.run(debug=True)