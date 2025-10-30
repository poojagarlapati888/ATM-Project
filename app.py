from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

accounts = {}  # <-- use this dictionary to store account data

# route for account creation
@app.route('/')
def Home():
    return render_template('index.html')

# route to store account details
@app.route('/create', methods=['POST'])
def Create():
    accno = request.form['accno']
    name = request.form['name']
    balance = int(request.form['balance'])
    accounts[accno] = {'name': name, 'balance': balance}
    return redirect(url_for("Dashboard", accno=accno))

# route for dashboard
@app.route('/dashboard/<accno>')
def Dashboard(accno):
    data = accounts[accno]
    return render_template('dashboard.html', data=data, accno=accno)

# route for deposit
@app.route('/deposit/<accno>', methods=['POST'])
def Deposit(accno):
    amount = int(request.form['amount'])
    accounts[accno]['balance'] += amount
    return redirect(url_for("Dashboard", accno=accno))

# route for withdraw
@app.route('/withdraw/<accno>', methods=['POST'])
def Withdraw(accno):
    amount = int(request.form['amount'])
    accounts[accno]['balance'] -= amount   # fixed logic here: subtract instead of add
    return redirect(url_for("Dashboard", accno=accno))

if __name__ == '__main__':
    app.run(debug=True)
