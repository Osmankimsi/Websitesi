from flask import Flask
import random

facts_list = [
    "Teknolojik bağımlılıktan mustarip olan çoğu kişi, kendilerini şebeke kapsama alanı dışında bulduklarında veya cihazlarını kullanamadıkları zaman yoğun stres yaşarlar.",
    "2018 yılında yapılan bir araştırmaya göre 18-34 yaş arası kişilerin %50'den fazlası kendilerini akıllı telefonlarına bağımlı olarak görüyor.",
    "Sosyal ağların olumlu ve olumsuz yanları vardır ve bu platformları kullanırken her ikisinin de farkında olunmalıdır."
]

app = Flask(__name__)

@app.route("/")
def index():
    return '''
    <h1>Ana Sayfa</h1>
    <a href="/random_fact">📌 Rastgele Gerçek</a><br><br>
    <a href="/coin">🪙 Yazı Tura Oyna</a>
    '''

@app.route("/random_fact")
def fact():
    return f'<p>{random.choice(facts_list)}</p><a href="/">Geri dön</a>'

@app.route("/coin")
def coin():
    result = random.choice(["Yazı", "Tura"])
    return f'''
    <h2>Sonuç: {result}</h2>
    <a href="/coin">Tekrar at</a><br>
    <a href="/">Ana sayfa</a>
    '''

app.run(debug=True)
