import streamlit as st
#import altair as alt1
import pandas as pd

st.title("Simple Altair Chart")

# Create simple data
data = pd.DataFrame({
    'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
    'Sales': [250, 300, 280, 350, 400, 380]
})

# Create a bar chart
#chart = alt1.Chart(data).mark_bar().encode(
 #   x='Month',
 #   y='Sales',
 #   color=alt1.value('steelblue')
#)

# Display the chart
#st.altair_chart(chart, use_container_width=True)

# Show the data
#st.write("Data:")
#st.dataframe(data)