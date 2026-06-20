
import streamlit as st
st.title("Trigger order calculator")
'''
Trigger order calculator is a 
tool used to 
determine the specific 
price point at which a 
pre-set order becomes active, 
or to calculate the resulting 
Trigger Price for futures and 
options positions.
'''
token = float()
pivot_price = 0.0
token_price = 0.0
ratio = 0.0
number_steps = 0

token = st.number_input("Enter the number of token:", value=token)
pivot_price = st.number_input("Enter the pivot price:", value=pivot_price)
ratio = st.number_input("Enter the trade ratio in %:", value=ratio)

def take_profit(pivot_price,ratio,token):
    take_profit = pivot_price + pivot_price*ratio/100
    take_profit_price = take_profit/token
    sell = pivot_price*ratio/100 / take_profit_price
    return take_profit_price,sell

def trigger(pivot_price,ratio,token):
    trigger = pivot_price - pivot_price*ratio/100
    trigger_price = trigger/token
    buy = pivot_price*ratio/100 / trigger_price
    return trigger_price,buy

if st.button("Calculate"):
    take_profit_price, sell = take_profit(pivot_price, ratio, token)
    trigger_price, buy = trigger(pivot_price, ratio, token)
    st.write(f"Take profit price: {take_profit_price:.2f} $")
    st.write(f"Number of token to sell: {sell:.2f}")
    st.write(f"Trigger price: {trigger_price:.2f} $")
    st.write(f"Number of token to buy: {buy:.2f}")