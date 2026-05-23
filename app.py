from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

# Database configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db = SQLAlchemy(app)

# Expense table
class Expense(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(100), nullable=False)

    amount = db.Column(db.Float, nullable=False)

# Home page
@app.route('/')

def home():

    expenses = Expense.query.all()

    total = sum(expense.amount for expense in expenses)

    # Pie chart data
    labels = [expense.title for expense in expenses]

    amounts = [expense.amount for expense in expenses]

    # Create pie chart
    if amounts:

        plt.figure(figsize=(5,5))

        plt.pie(
            amounts,
            labels=labels,
            autopct='%1.1f%%'
        )

        plt.title("Expense Distribution")

        # Save chart
        plt.savefig('static/chart.png')

        plt.close()

    return render_template(
        'index.html',
        expenses=expenses,
        total=total
    )

# Add expense
@app.route('/add', methods=['POST'])

def add():

    title = request.form['title']

    amount = request.form['amount']

    new_expense = Expense(
        title=title,
        amount=float(amount)
    )

    db.session.add(new_expense)

    db.session.commit()

    return redirect('/')

# Delete expense
@app.route('/delete/<int:id>')

def delete(id):

    expense = Expense.query.get(id)

    db.session.delete(expense)

    db.session.commit()

    return redirect('/')

# Run app
if __name__ == "__main__":

    with app.app_context():

        db.create_all()

    app.run(debug=True)