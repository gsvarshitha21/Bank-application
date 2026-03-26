import streamlit as st

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(page_title="Banking App", page_icon="🏦", layout="centered")

# ---------------- CUSTOM CSS ---------------- #
st.markdown("""
    <style>
        .main {
            background-color: #f5f7fa;
        }
        .stButton>button {
            background-color: #4CAF50;
            color: white;
            border-radius: 8px;
            height: 45px;
            width: 100%;
        }
        .stTextInput, .stNumberInput {
            border-radius: 8px;
        }
        .card {
            padding: 20px;
            border-radius: 12px;
            background-color: white;
            box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
            margin-bottom: 20px;
        }
    </style>
""", unsafe_allow_html=True)


# ---------------- CLASS ---------------- #
class BankingApplication:
    bank_name = 'Canara Bank'

    def __init__(self, name, acc_num, age, mobile_number, balance):
        self.name = name
        self.acc_num = acc_num
        self.age = age
        self.mobile_number = mobile_number
        self.balance = balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return f"✅ Withdrawn ₹{amount}. Remaining balance: ₹{self.balance}"
        else:
            return "❌ Insufficient Balance"

    def deposit(self, amount):
        self.balance += amount
        return f"✅ Deposited ₹{amount}. Total balance: ₹{self.balance}"

    def update_mobile_number(self, new_num):
        self.mobile_number = new_num
        return f"📱 Mobile updated to {self.mobile_number}"

    def check_balance(self):
        return f"💰 Current balance: ₹{self.balance}"


# ---------------- SESSION ---------------- #
if "account" not in st.session_state:
    st.session_state.account = None


# ---------------- SIDEBAR ---------------- #
st.sidebar.title("🏦 Navigation")
menu = st.sidebar.radio("Go to", ["Create Account", "Banking Services"])


# ---------------- HEADER ---------------- #
st.title("🏦 Canara Bank App")
st.write("A simple and clean banking interface")


# ---------------- CREATE ACCOUNT ---------------- #
if menu == "Create Account":
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🧾 Create New Account")

    name = st.text_input("👤 Name")
    acc_num = st.text_input("🔢 Account Number")
    age = st.number_input("🎂 Age", min_value=1)
    mobile = st.text_input("📱 Mobile Number")
    balance = st.number_input("💵 Initial Balance", min_value=0)

    if st.button("Create Account"):
        if name and acc_num and mobile:
            st.session_state.account = BankingApplication(
                name, acc_num, age, mobile, balance
            )
            st.success("🎉 Account created successfully!")
        else:
            st.error("⚠️ Please fill all fields")

    st.markdown('</div>', unsafe_allow_html=True)


# ---------------- BANKING SERVICES ---------------- #
elif menu == "Banking Services":
    if not st.session_state.account:
        st.warning("⚠️ Please create an account first")
    else:
        acc = st.session_state.account

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.subheader(f"👋 Welcome, {acc.name}")

        option = st.selectbox(
            "Select Service",
            ["Deposit", "Withdraw", "Check Balance", "Update Mobile"]
        )

        if option == "Deposit":
            amount = st.number_input("Enter amount", min_value=0)
            if st.button("Deposit"):
                st.success(acc.deposit(amount))

        elif option == "Withdraw":
            amount = st.number_input("Enter amount", min_value=0)
            if st.button("Withdraw"):
                result = acc.withdraw(amount)
                if "❌" in result:
                    st.error(result)
                else:
                    st.success(result)

        elif option == "Check Balance":
            if st.button("Check Balance"):
                st.info(acc.check_balance())

        elif option == "Update Mobile":
            new_mobile = st.text_input("Enter new mobile number")
            if st.button("Update"):
                st.success(acc.update_mobile_number(new_mobile))

        st.markdown('</div>', unsafe_allow_html=True)