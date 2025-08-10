import streamlit as st
import requests


st.title("Machine learning based house prediction")
st.text("fill all the  below details to know your  house price")

col11,col12=st.columns(2)
with col11:
    name=st.text_input("Name:")

with col12:
    name=st.text_input("ph No:")

col1,col2,col3,col4,col5,col6,col7,col8,col9,col10=st.columns(10)

with col1 :
    bedrooms=st.number_input("bedrooms ex:")

with col2 :
   bathrooms=st.number_input("bathrooms ex:")

with col3 :
    sqft_living=st.number_input("sqft_living ex:")
with col4 :
   sqft_lot=st.number_input("sqft_lot ex:")
with col5 :
  floors=st.number_input("floors ex:")
with col6 :
   waterfront=st.number_input("waterfront ex: or ")
with col7 :
    view=st.number_input("view ex:")
with col8 :
    condition=st.number_input("condition ex:")
with col9 :
   yr_built=st.number_input("yr_built ex:")

with col10 :
   yr_renovated=st.number_input("yr_renovated ex:")






click=st.button("submit")
if click:
    st.text( bedrooms )
    st.text( bathrooms )
    st.text( sqft_living )
    st.text( sqft_lot )
    st.text( floors )
    st.text( waterfront)
    st.text( view )
    st.text( condition )
    st.text( yr_built )
    st.text( yr_renovated )  
    data={
        "bedrooms": float(bedrooms),
        "bathrooms": float(bathrooms),
        "sqft_living": float(sqft_living),
        "sqft_lot": float(sqft_lot),
        "floors": float(floors),
        "waterfront": int(waterfront),
        "view": int(view),
        "condition": int(condition),
        "yr_built": int(yr_built),
        "yr_renovated": int(yr_renovated) if yr_renovated > 0 else 0

    }
    response=requests.post("http://localhost:5000/predict",json=data)
    result=response.json()
    st.title(f'predicted price{str(result["price"])}')