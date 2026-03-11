https://bjdkkam6zdphsscbw8hef7.streamlit.app/

1. Streamlit Library

Streamlit is a Python framework used to build web applications easily.
It allows developers to create interactive applications using only Python without needing HTML, CSS, or JavaScript.

In this banking application, Streamlit is used to create the user interface, such as:

Text fields for entering user information

Buttons for performing banking operations

Dropdown menus for selecting operations

Displaying results like balance or transaction messages.

2. BankApplication Class

The BankApplication class represents the banking system.
It contains all the data and operations related to a bank account.

This class stores customer details such as:

Name

Account number

Age

Mobile number

Account balance

It also defines the actions that a customer can perform in the banking system.

3. Account Creation

When a user enters their personal information in the application, a new bank account object is created using the BankApplication class.

This object stores the user’s details and keeps track of the account balance.

4. Deposit Operation

The deposit operation allows the user to add money to their bank account.

When the user enters an amount and selects deposit:

The system increases the current balance.

The updated balance is shown to the user.

This operation helps customers add funds to their account.

5. Withdraw Operation

The withdraw operation allows the user to take money from their account.

Before withdrawing money, the system checks whether the account has enough balance.

If the balance is sufficient, the requested amount is deducted.

If the balance is insufficient, the system displays an error message.

This prevents the account from going into a negative balance.

6. Update Mobile Number

The update mobile number feature allows the user to change their registered mobile number.

This is useful if the customer changes their phone number and wants to update it in the bank records.

7. Check Balance

The check balance feature allows the user to view the current amount available in their account.

It simply displays the total balance stored in the system.

8. Session State

Streamlit normally refreshes the page whenever a button is pressed.
To prevent losing account information during refresh, session state is used.

Session state keeps the account data stored during the entire session, so the user can perform multiple operations like deposit, withdraw, and check balance without losing their data.

9. User Interface

The application provides a simple banking dashboard where users can:

Create an account

Select banking operations

Enter transaction details

View transaction results

The interface makes the banking system interactive and easy to use.
