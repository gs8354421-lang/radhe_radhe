from flask import Flask, request

app = Flask(__name__)

# १. मुख्य पेज (नाव फॉर्म आणि नाम महात्म्य)
@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        user_name = request.form.get("username", "").strip()
        if not user_name:
            user_name = "भक्त"
            
        return f"""
        <!DOCTYPE html>
        <html lang="mr">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>राधे राधे - नाम महात्म्य</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    background: linear-gradient(135deg, #fff3e0, #ffe0b2);
                    color: #4e2600;
                    text-align: center;
                    padding: 20px;
                    margin: 0;
                }}
                .card {{
                    background: #e8f5e9;
                    max-width: 600px;
                    margin: 30px auto;
                    padding: 30px;
                    border-radius: 15px;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                    border-top: 6px solid #ff6f00;
                }}
                h1 {{ color: #e65100; font-size: 28px; }}
                h2 {{ color: #bf360c; font-size: 22px; margin-top: 25px; }}
                p {{ font-size: 18px; line-height: 1.7; text-align: justify; }}
                
                /* दोन बटणे एका रांगेत आणण्यासाठी Flexbox */
                .btn-group {{
                    display: flex;
                    justify-content: center;
                    gap: 15px;
                    margin-top: 25px;
                }}
                .btn {{
                    padding: 10px 20px;
                    background-color: #ff6f00;
                    color: white;
                    text-decoration: none;
                    border-radius: 8px;
                    font-weight: bold;
                }}
                .btn-green {{
                    background-color: #2e7d32;
                }}
            </style>
        </head>
        <body>
            <div class="card">
                <h1>🌸 राधे राधे, {user_name} जी! 🌸</h1>
                <hr style="border: 0.5px solid #c8e6c9;">
                <h2>✨ श्री राधा नाम महात्म्य ✨</h2>
                <p>
                    कलियुगात भगवंताच्या प्राप्तीचा सर्वात सोपा आणि श्रेष्ठ मार्ग म्हणजे <b>'नामस्मरण'</b> होय. 
                    'राधे' हे केवळ दोन अक्षरांचे नाव नसून ती प्रत्यक्ष प्रेम आणि भक्तीची शक्ती आहे. 
                    जेव्हा आपण अंतःकरणापासून 'राधे राधे' म्हणतो, तेव्हा मनातील सर्व चिंता, दुःख आणि नकारात्मकता दूर होते.
                </p>
                <p>
                    संतांनी सांगितले आहे की, ज्याच्या मुखात सदैव 'राधे' नाम असते, त्याच्यावर स्वतः श्रीकृष्णाची अखंड कृपा राहते. 
                    चला, आजपासून प्रत्येक श्वासासोबत प्रेमाने म्हणूया — <b>राधे राधे!</b>
                </p>
                
                <div class="btn-group">
                    <a href="/" class="btn">मागे जा</a>
                    <!-- नवीन पेजची लिंक -->
                    <a href="/aarti" class="btn btn-green">आरती वाचा 🪔</a>
                </div>
            </div>
        </body>
        </html>
        """

    return """
    <!DOCTYPE html>
    <html lang="mr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>स्वागत आहे - राधे राधे</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #fff3e0, #ffe0b2);
                display: flex;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                padding: 15px;
            }
            .box {
                background: white;
                padding: 35px;
                border-radius: 15px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                text-align: center;
                max-width: 400px;
                width: 100%;
                border-top: 6px solid #ff6f00;
            }
            h2 { color: #e65100; margin-bottom: 20px; }
            input[type="text"] {
                width: 90%;
                padding: 12px;
                font-size: 16px;
                border: 2px solid #ffcc80;
                border-radius: 8px;
                margin-bottom: 20px;
                outline: none;
            }
            button {
                background-color: #ff6f00;
                color: white;
                border: none;
                padding: 12px 25px;
                font-size: 18px;
                border-radius: 8px;
                cursor: pointer;
                font-weight: bold;
                width: 96%;
            }
            .aarti-link {
                display: block;
                margin-top: 15px;
                color: #2e7d32;
                font-weight: bold;
                text-decoration: none;
            }
        </style>
    </head>
    <body>
        <div class="box">
            <h2>🙏 आपले शुभ नाव टाका 🙏</h2>
            <form method="POST">
                <input type="text" name="username" placeholder="येथे तुमचे नाव लिहा..." required>
                <br>
                <button type="submit">पुढे पहा ✨</button>
            </form>
            <!-- मुख्य पेजवरून थेट आरती पेजवर जाण्याची लिंक -->
            <a href="/aarti" class="aarti-link">थेट आरती संग्रह पहा 🪔 →</a>
        </div>
    </body>
    </html>
    """

# २. नवीन दुसरे पेज: आरती संग्रह (/aarti)
@app.route("/aarti")
def aarti():
    return """
    <!DOCTYPE html>
    <html lang="mr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>श्री राधा-कृष्ण आरती</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: linear-gradient(135deg, #fff3e0, #ffe0b2);
                color: #4e2600;
                text-align: center;
                padding: 20px;
                margin: 0;
            }
            .card {
                background: #fff8e1;
                max-width: 600px;
                margin: 30px auto;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                border-top: 6px solid #2e7d32;
            }
            h1 { color: #2e7d32; font-size: 26px; }
            .aarti-text {
                font-size: 19px;
                line-height: 2;
                margin: 25px 0;
                font-weight: 500;
            }
            .btn {
                display: inline-block;
                padding: 10px 25px;
                background-color: #ff6f00;
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-weight: bold;
            }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>🪔 श्री राधाजींची आरती 🪔</h1>
            <hr style="border: 0.5px solid #ffe082;">
            <div class="aarti-text">
                आरती श्री वृषभानुसुता की ।<br>
                मंजुल मूर्ति मोहन ममता की ॥<br><br>
                त्रिविध तापयुत संसृति नाशिनी ।<br>
                विमल विवेकविराग विकासिनि ॥<br><br>
                पावन प्रभु पद प्रीति प्रकाशिनि ।<br>
                सुंदरतम छवि सुंदरता की ॥<br><br>
                <b>॥ जय श्री राधे ॥</b>
            </div>
            <a href="/" class="btn">← मुख्य पेजवर जा</a>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
