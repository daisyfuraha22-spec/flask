#   import the flask framework
from flask import * 

# below we create a web server application 
app =Flask(__name__)

# below we create the home route 
# routing is connecting diffrent functions to difrrent functions.we do this by the help ofa decorator.
@app.route("/api/home")
def home():
    return jsonify({"message":"home route accessed"})


# below is the products route


@app.route("/api/products")
def products():
    return jsonify({"message":"Welcome to the products route"})

# below is a route for addition 
@app.route("/api/calc",methods={"POST"})
def calculator():
    if request.method == "POST":
        number1 = request.form["number1"]
        number2 = request.form["number2"]
        print(number2)
        return jsonify({"The inserted number is:":number2}) 








 





# below we run the application 
app.run(debug=True)  