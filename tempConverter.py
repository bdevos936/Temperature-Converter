from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/convert', methods=['GET'])
def convert():
    value = request.args.get('value')
    to_unit = request.args.get('to', 'C').upper()

    # make sure a value is entered
    if value is None:
        return jsonify({
            "success": False,
            "error": "Missing 'value' parameter."
        }), 400

    # make sure it's a valid number
    try:
        temp = float(value)
    except ValueError:
        return jsonify({
            "success": False,
            "error": f"Invalid value '{value}'. Must be a number."
        }), 400

    # check that unit is either C or F
    if to_unit not in ('C', 'F'):
        return jsonify({
            "success": False,
            "error": f"Invalid unit '{to_unit}'. Use 'C' or 'F'."
        }), 400

    # do the conversion
    if to_unit == 'C':
        converted = round((temp - 32) * 5 / 9, 1)
        result = {"fahrenheit": temp, "celsius": converted}
    else:
        converted = round((temp * 9 / 5) + 32, 1)
        result = {"celsius": temp, "fahrenheit": converted}

    # figure out description based on the fahrenheit value
    f_temp = temp if to_unit == 'C' else converted
    if f_temp <= 32:
        description = "Freezing"
    elif f_temp <= 50:
        description = "Cold"
    elif f_temp <= 65:
        description = "Sweater Weather"
    elif f_temp <= 80:
        description = "Nice Weather"
    elif f_temp <= 95:
        description = "Hot"
    else:
        description = "Too Hot"

    result["success"] = True
    result["description"] = description
    return jsonify(result)


if __name__ == '__main__':
    app.run(port=5001, debug=True)