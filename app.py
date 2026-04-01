import streamlit as st

st.title("利益計算ツール")

cost = st.number_input("原価（円）", min_value=0)
frofit_par = st.number_input("目標利益率（%）", min_value=0)
quantity = st.number_input("仕入数 (個)", min_value=0)
Sales_completion_rate = st.number_input("売買成立率 (%)", min_value=0)
fixed_cost = st.number_input("会場費（円）", min_value=0)

if st.button("計算"):
    price = cost / (1 - (frofit_par / 100) )
    revenue = price * quantity * (Sales_completion_rate / 100)
    total_cost = cost * quantity
    profit = revenue - total_cost - fixed_cost 

    st.subheader("結果")
    st.write(f"売上: {revenue} 円")
    st.write(f"総コスト: {total_cost + fixed_cost} 円")
    st.write(f"利益: {profit} 円")


    if profit > 0:
        st.success("黒字")
    elif profit < 0:
        st.error("赤字")
    else:
        st.info("トントン")