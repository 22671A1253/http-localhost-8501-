import streamlit as st

class BankApplication:
    bank_name = "SBI"

    def __init__(self, name, account_number, age, mobile_number, balance):
        self.name = name
        self.account_number = account_number
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount < self.balance:
            self.balance -= amount
            return f"✅ Transaction Successful. Collected ₹{amount}"
        else:
            return "❌ Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"✅ Deposit Successful. Total Balance: ₹{self.balance}"

    def update_mobile(self, new_number):
        self.mobile_number = new_number
        return f"📱 Mobile number updated: {self.mobile_number}"

    def check_balance(self):
        return f"💰 Total Account Balance: ₹{self.balance}"


# ---------- Page Config ----------
st.set_page_config(page_title="SBI Banking App", page_icon="🏦", layout="wide")


# ---------- Custom CSS ----------
st.markdown("""
<style>
.main-title{
font-size:40px;
font-weight:bold;
text-align:center;
color:#1f77b4;
}

.card{
padding:20px;
border-radius:10px;
background-color:#f2f6ff;
box-shadow:0px 0px 10px rgba(0,0,0,0.1);
}

.operation{
background-color:#ffffff;
padding:15px;
border-radius:10px;
box-shadow:0px 0px 5px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)


# ---------- Title ----------
st.markdown('<p class="main-title">🏦 SBI Digital Banking</p>', unsafe_allow_html=True)


if "account" not in st.session_state:
    st.session_state.account = None


# ---------- Account Creation ----------
st.markdown("### Create New Account")

col1, col2 = st.columns(2)

with col1:
    name = st.text_input("👤 Name")
    age = st.number_input("🎂 Age", min_value=1)

with col2:
    account_number = st.text_input("🏧 Account Number")
    mobile = st.text_input("📱 Mobile Number")

balance = st.number_input("💵 Initial Deposit", min_value=0)

if st.button("Create Account"):
    st.session_state.account = BankApplication(name, account_number, age, mobile, balance)
    st.success("🎉 Account Created Successfully!")


# ---------- Operations ----------
if st.session_state.account:

    acc = st.session_state.account

    st.markdown("---")
    st.subheader("Bank Operations")

    operation = st.selectbox(
        "Select Operation",
        ["Deposit", "Withdraw", "Check Balance", "Update Mobile"]
    )

    st.markdown('<div class="operation">', unsafe_allow_html=True)

    if operation == "Deposit":
        amount = st.number_input("Enter amount to deposit", min_value=1)
        if st.button("Deposit Money"):
            st.success(acc.deposit(amount))

    elif operation == "Withdraw":
        amount = st.number_input("Enter amount to withdraw", min_value=1)
        if st.button("Withdraw Money"):
            st.success(acc.withdraw(amount))

    elif operation == "Check Balance":
        if st.button("Show Balance"):
            st.info(acc.check_balance())

    elif operation == "Update Mobile":
        new_mobile = st.text_input("Enter new mobile number")
        if st.button("Update Mobile"):
            st.success(acc.update_mobile(new_mobile))

    st.markdown('</div>', unsafe_allow_html=True)


# ---------- Account Info ----------
if st.session_state.account:

    st.markdown("---")
    st.subheader("Account Information")

    acc = st.session_state.account

    col1, col2, col3 = st.columns(3)

    col1.metric("Account Holder", acc.name)
    col2.metric("Account Number", acc.account_number)
    col3.metric("Balance ₹", acc.balance)