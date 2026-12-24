from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def calculator():
    result = ""
    if request.method == "POST":
        num1 = float(request.form.get("num1"))
        num2 = float(request.form.get("num2"))
        op = request.form.get("operation")

        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            result = num1 / num2 if num2 != 0 else "0 ने भाग देता येत नाही"

    return f"""
    <html>
    <body>
        <h2>साधा कॅल्क्युलेटर</h2>
        <form method="POST">
           <h3> पहिला अंक: <input type="number" name="num1" step="any" required><br><br></h3>
            <br><br>
            <br><br>
            <br><br>
            दुसरा अंक: <input type="number" name="num2" step="any" required><br><br>
            क्रिया निवडा: 
            <select name="operation">
                <option value="+">बेरीज (+)</option>
                <option value="-">वजाबाकी (-)</option>
                <option value="*">गुणाकार (*)</option>
                <option value="/">भागाकार (/)</option>
            </select><br><br>
            <button type="submit">मोजा (Calculate)</button>
        </form>
        <h3>उत्तर: {result}</h3>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(debug=True)
