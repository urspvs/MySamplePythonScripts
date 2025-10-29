import streamlit as st
import pandas as pd
import time
import matplotlib.pyplot as plt
import plotly.express as px
st.title("Simple Graphical Presentation!!")
df = pd.DataFrame({'col1': [1, 2, 3], 'col2': [4, 5, 6]})
# Matplotlib
fig, ax = plt.subplots()
ax.plot([1, 2, 3], [1, 4, 9])
st.pyplot(fig)

# Plotly
fig = px.scatter(df, x='col1', y='col2')
st.plotly_chart(fig)

with st.spinner("Loading..."):
    time.sleep(2)
st.success("Done!")
# Initialize state
if 'count' not in st.session_state:
    st.session_state.count = 0
# Update state
if st.button('Increment'):
    st.session_state.count += 1

st.write(f"Count: {st.session_state.count}")
tab1, tab2, tab3 = st.tabs(["Overview", "Data", "Analysis"])
with tab1:
    st.write("Overview content")
with tab2:
    st.write("Data content")
with tab3:
    st.write("Analysis content")
with st.expander("See details"):
    st.write("Hidden content")
st.metric("Revenue", "$1.2M", "+12%")
progress_bar = st.progress(0)
for i in range(100):
    progress_bar.progress(i + 1)
    time.sleep(0.01)
st.info("Info message")
st.warning("Warning message")
st.error("Error message")
st.success("Success message")
with st.form("my_form"):
    name = st.text_input("Name")
    age = st.slider("Age", 0, 100)
    submitted = st.form_submit_button("Submit")
    
    if submitted:
        st.write(f"Hello {name}, age {age}")
        

uploaded = st.file_uploader("Choose file", type=['csv', 'xlsx', 'json'])
if uploaded:
    df = pd.read_csv(uploaded)
    st.dataframe(df)
    # Download button
    st.download_button(
    label="Download data",
    data=df.to_csv(index=False),file_name='data.csv',mime='text/csv'
    )

