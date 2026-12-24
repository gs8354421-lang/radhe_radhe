from flask import Flask

app = Flask(__name__)

# १. सर्व स्तोत्रांचा डेटा (येथे तुम्ही नवीन स्तोत्रे सहज जोडू शकता)
STOTRAS = {
    "ganpati": {
        "title": "श्री गणपती स्तोत्र (संकटनाशन)",
        "content": """
        प्रणम्य शिरसा देवं गौरीपुत्रं विनायकम् ।<br>
        भक्तावासं स्मरेन्नित्यमायुःकामार्थसिद्धये ॥ १ ॥<br><br>
        प्रथमं वक्रतुण्डं च एकदन्तं द्वितीयकम् ।<br>
        तृतीयं कृष्णपिङ्गाक्षं गजवक्त्रं चतुर्थकम् ॥ २ ॥<br><br>
        <b>॥ इति श्रीनारदपुराणे संकटनाशनं नाम श्रीगणपतिस्तोत्रं सम्पूर्णम् ॥</b>
        """
    },
    "maruti": {
        "title": "श्री मारुती स्तोत्र (भीमरूपी)",
        "content": """
        भीमरूपी महारुद्रा वज्रहनुमान मारुती ।<br>
        वनारी अंजनीसूता रामदूता प्रभंजना ॥ १ ॥<br><br>
        महाबळी प्राणदाता सकळां उठवी बळें ।<br>
        सौख्यकारी दुःखहारी धूर्त वैष्णव गायका ॥ २ ॥<br><br>
        <b>॥ श्रीराम समर्थ ॥</b>
        """
    },
    "ramraksha": {
        "title": "श्री रामरक्षा स्तोत्र",
        "content": """
        श्रीगणेशाय नमः । अस्य श्रीरामरक्षास्तोत्रमन्त्रस्य ।<br>
        बुधकौशिक ऋषिः । श्रीसीतारामचंद्रो देवता । अनुष्टुप् छंदः ।<br><br>
        चरितं रघुनाथस्य शतकोटिप्रविस्तरम् ।<br>
        एकैकमक्षरं पुंसां महापातकनाशनम् ॥ १ ॥<br><br>
        <b>॥ शुभं भवतु ॥</b>
        """
    }
}

# २. सर्व पेजेसवर दिसणारा एकच कॉमन डिझाइन साचा (Template)
def render_page(title, body_html):
    return f"""
    <!DOCTYPE html>
    <html lang="mr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{title}</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #fff3e0;
                color: #4e2600;
                text-align: center;
                padding: 20px;
                margin: 0;
            }}
            /* वरचा नेव्हिगेशन बार (सर्व पेजेसला जोडणारा मेनू) */
            .navbar {{
                background: #e65100;
                padding: 12px;
                border-radius: 10px;
                max-width: 600px;
                margin: 0 auto 20px auto;
                display: flex;
                justify-content: center;
                flex-wrap: wrap;
                gap: 10px;
            }}
            .navbar a {{
                color: white;
                text-decoration: none;
                font-weight: bold;
                padding: 6px 12px;
                border-radius: 5px;
                background: rgba(255, 255, 255, 0.15);
            }}
            .navbar a:hover {{
                background: rgba(255, 255, 255, 0.3);
            }}
            .card {{
                background: white;
                max-width: 600px;
                margin: 0 auto;
                padding: 25px;
                border-radius: 15px;
                box-shadow: 0 4px 10px rgba(0,0,0,0.1);
                line-height: 1.9;
                font-size: 18px;
            }}
            .list-btn {{
                display: block;
                background: #ffe0b2;
                color: #bf360c;
                padding: 15px;
                margin: 12px 0;
                border-radius: 10px;
                text-decoration: none;
                font-weight: bold;
                font-size: 20px;
            }}
            .list-btn:hover {{ background: #ffcc80; }}
        </style>
    </head>
    <body>
        <!-- प्रत्येक पेजवर दिसणारी Inter-linking पट्टी -->
        <div class="navbar">
            <a href="/">🏠 मुख्य पान</a>
            <a href="/stotra/ganpati">गणपती स्तोत्र</a>
            <a href="/stotra/maruti">मारुती स्तोत्र</a>
            <a href="/stotra/ramraksha">रामरक्षा</a>
        </div>

        <div class="card">
            {body_html}
        </div>
    </body>
    </html>
    """

# ३. मुख्य पान (Home Page)
@app.route("/")
def home():
    links_html = "<h2>🙏 श्री स्तोत्र संग्रह 🙏</h2><p>वाचण्यासाठी खालीलपैकी स्तोत्र निवडा:</p>"
    for key, data in STOTRAS.items():
        links_html += f'<a href="/stotra/{key}" class="list-btn">{data["title"]} →</a>'
    return render_page("स्तोत्र संग्रह - मुख्य पान", links_html)

# ४. सर्व स्तोत्रांसाठी एकच डायनॅमिक पेज (Dynamic Route)
@app.route("/stotra/<stotra_id>")
def show_stotra(stotra_id):
    stotra = STOTRAS.get(stotra_id)
    if not stotra:
        return render_page("सापडले नाही", "<h2>हे स्तोत्र उपलब्ध नाही.</h2><a href='/'>मागे जा</a>")
    
    # पुढच्या स्तोत्रावर जाण्यासाठी बटण तयार करणे
    keys = list(STOTRAS.keys())
    next_index = (keys.index(stotra_id) + 1) % len(keys)
    next_key = keys[next_index]
    next_title = STOTRAS[next_key]["title"]

    content_html = f"""
        <h2 style="color: #e65100;">{stotra['title']}</h2>
        <hr style="border: 0.5px solid #ffe0b2;">
        <p>{stotra['content']}</p>
        <hr style="border: 0.5px solid #ffe0b2;">
        <a href="/stotra/{next_key}" class="list-btn" style="font-size: 16px;">पुढचे वाचा: {next_title} ➔</a>
    """
    return render_page(stotra["title"], content_html)

if __name__ == "__main__":
    app.run(debug=True)
