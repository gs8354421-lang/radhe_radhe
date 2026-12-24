from flask import Flask, request, jsonify

app = Flask(__name__)

# १. मुख्य पेज (HTML + JavaScript Fetch)
@app.route("/")
def index():
    return """
    <html>
    <body>
        <h2>पेज रिफ्रेश न होता POST आणि DELETE</h2>
        
        <!-- POST साठी इनपुट -->
        <input type="text" id="msgInput" placeholder="काहीतरी लिहा...">
        <button onclick="sendPost()">पाठवा (POST)</button>
        
        <!-- DELETE साठी बटण -->
        <button onclick="sendDelete()">काढून टाका (DELETE)</button>
        
        <h3 id="status">येथे उत्तर दिसेल...</h3>

        <script>
            // १. POST फंक्शन (डेटा पाठवणे)
            async function sendPost() {
                let text = document.getElementById("msgInput").value;
                
                // सर्व्हरला पडद्यामागे POST रिक्वेस्ट पाठवणे
                let response = await fetch("/api/data", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ message: text })
                });
                
                let result = await response.json();
                document.getElementById("status").innerText = result.reply;
            }

            // २. DELETE फंक्शन (डेटा डिलीट करणे)
            async function sendDelete() {
                // सर्व्हरला पडद्यामागे DELETE रिक्वेस्ट पाठवणे
                let response = await fetch("/api/data", {
                    method: "DELETE"
                });
                
                let result = await response.json();
                document.getElementById("status").innerText = result.reply;
                document.getElementById("msgInput").value = "";
            }
        </script>
    </body>
    </html>
    """

# २. सर्व्हरचा भाग जो POST आणि DELETE हाताळतो
@app.route("/api/data", methods=["POST", "DELETE"])
def handle_data():
    if request.method == "POST":
        data = request.get_json()
        user_msg = data.get("message", "")
        return jsonify({"reply": f"सर्व्हरने सेव्ह केले: {user_msg} ✅"})
        
    elif request.method == "DELETE":
        return jsonify({"reply": "सर्व्हरवरून माहिती डिलीट झाली! 🗑️"})

if __name__ == "__main__":
    app.run(debug=True)
