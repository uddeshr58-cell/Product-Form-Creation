
import streamlit as st

st.set_page_config(page_title="Product Form", page_icon="🛒")

st.title("🛒 Product Form")
st.write("Enter your product details below.")

with st.form("product_form"):

    name = st.text_input("Product Name")

    category = st.selectbox(
        "Product Category",
        ["Electronics", "Clothing", "Food", "Other"]
    )

    price = st.number_input(
        "Product Price (₹)", min_value=0.0
    )

    quantity = st.number_input(
        "Quantity", min_value=1, step=1
    )

    submit = st.form_submit_button("Submit Product")

if submit:
    if name.strip():
        total = price * quantity

        st.success("Product Added Successfully!")

        st.subheader("Product Details")
        st.write("Product Name:", name)
        st.write("Category:", category)
        st.write("Price: ₹", price)
        st.write("Quantity:", quantity)
        st.write("Total Amount: ₹", total)
    else:
        st.error("Please enter product name.")

