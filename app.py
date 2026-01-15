from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# @app.route('/')
# def hello_world():
#     return 'Hello, World!'

@app.route('/welcome')
def welcome():
    return "Welcome to my app"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/pass/<int:score>')
def success(score):
    return f"The person has passed and the score is {score}"


@app.route('/fail/<int:score>')
def fail(score):
    return f"The person has failed and the score is {score}"

@app.route('/calculate', methods=['POST', 'GET'])
def calculate():
    if request.method == 'GET':
        return render_template('form.html')
    else:
        maths = float(request.form['math'])
        science = float(request.form['science'])
        history = float(request.form['history'])

        average_score = (maths+science+history) / 3

        # result = ''
        # if average_score >= 50:
        #     result = 'success'
        # else:
        #     result = 'fail'

        # return redirect(url_for(result, score=average_score))
        return render_template('result.html', results = average_score)

@app.route('/api/calculate', methods=['POST'])
def api_calculate():
    data = request.get_json()

    maths = data['math']
    science = data['science']
    history = data['history']

    average_score = (maths+science+history) / 3

    result = 'pass' if average_score >= 50 else 'fail'

    return jsonify({'result': result, 'average_score': average_score})




if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)