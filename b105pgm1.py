import  streamlit as st
import numpy as np
import pandas as pd
st.title("THIS IS OUR FIRST PROJECT USING IDE FOR PYTHON!!!!")
st.write("This is created with python streamlit!!!")

df=pd.DataFrame({"names":['sachin','virat','romit'],"marks":[20,30,40]})
st.write(df)
data=np.array([10,20,21,45,80])
st.line_chart(data)
