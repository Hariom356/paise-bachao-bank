from flask import Flask, render_template, request, redirect, url_for, session
from datetime import datetime
import uuid

app = Flask(__name__)
app.secret_key = "paise_bachao_secret_2025"

USER = {
    "username": "Hari Om Narayan Upreti",
    "password": "itic123",
    "account_number": "PB-2025-0001",
    "balance": 150000.00,
    "transactions": [
        {"id": str(uuid.uuid4()), "time": "2025-07-28 10:00:00", "detail": "Initial Deposit", "amount": "+₹1,50,000.00"},
    ],
    "last_action": None
}

def format_money(v):
    return f"₹{v:,.2f}"

@app.template_filter()
def money(value):
    return format_money(value)

@app.route('/')
def welcome():
    return render_template('welcome.html')

@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/feedback', methods=['GET','POST'])
def feedback():
    submitted = False
    if request.method == 'POST':
        submitted = True
    return render_template('feedback.html', submitted=submitted)

@app.route('/login', methods=['GET','POST'])
def login():
    error = None
    if request.method == 'POST':
        uname = request.form.get('username','').strip()
        pwd = request.form.get('password','')
        if uname.lower() == USER['username'].lower() and pwd == USER['password']:
            session['user'] = USER['username']
            return redirect(url_for('dashboard'))
        else:
            error = 'Invalid credentials. Please use the correct username and password.'
    return render_template('login.html', error=error)

@app.route('/dashboard', methods=['GET','POST'])
def dashboard():
    if not session.get('user'):
        return redirect(url_for('login'))
    message = None
    if request.method == 'POST':
        action = request.form.get('action')
        try:
            amount = float(request.form.get('amount','0').replace(',','').replace('₹',''))
        except:
            amount = 0.0
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        if action == 'deposit' and amount > 0:
            USER['balance'] += amount
            txn = {'id': str(uuid.uuid4()), 'time': now, 'detail': 'Deposit', 'amount': f'+₹{amount:,.2f}'}
            USER['transactions'].insert(0, txn)
            USER['last_action'] = txn
            message = f'Deposited {format_money(amount)} successfully.'
        elif action == 'withdraw' and 0 < amount <= USER['balance']:
            USER['balance'] -= amount
            txn = {'id': str(uuid.uuid4()), 'time': now, 'detail': 'Withdrawal', 'amount': f'-₹{amount:,.2f}'}
            USER['transactions'].insert(0, txn)
            USER['last_action'] = txn
            message = f'Withdrew {format_money(amount)} successfully.'
        elif action == 'refund':
            last = USER.get('last_action')
            if last:
                if last['amount'].startswith('-'):
                    refund_amt = float(last['amount'].replace('₹','').replace(',','').replace('-',''))
                    USER['balance'] += refund_amt
                    refund_txn = {'id': str(uuid.uuid4()), 'time': now, 'detail': f'Refund of {last["detail"]}', 'amount': f'+₹{refund_amt:,.2f}'}
                    USER['transactions'].insert(0, refund_txn)
                    message = f'Refunded {format_money(refund_amt)} (24×7 guarantee).'
                else:
                    message = 'Last transaction was credit; nothing to refund.'
            else:
                message = 'No previous transaction to refund.'
        else:
            message = 'Invalid operation or amount.'
    return render_template('dashboard.html', user=USER['username'], info=USER, message=message)

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
