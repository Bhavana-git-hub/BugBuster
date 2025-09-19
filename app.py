import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("final_health_dataset.csv")

# Title
st.title("Village-wise Waterborne Disease Dashboard")

# Village selection
village = st.selectbox("Select Village", df['Village'].unique())

village_data = df[df['Village'] == village]
st.write(village_data)

# Bar chart for diseases
st.subheader("Disease Cases")
st.bar_chart(village_data[['Diarrhea_Cases','Cholera_Cases','Typhoid_Cases']])

# Scatterplots
st.subheader("Scatterplots")
fig, ax = plt.subplots()
sns.scatterplot(x='Total_Coliform', y='Diarrhea_Cases', hue='Contamination', data=df, ax=ax)
st.pyplot(fig)

fig2, ax2 = plt.subplots()
sns.scatterplot(x='Total_Coliform', y='Cholera_Cases', hue='Contamination', data=df, ax=ax2)
st.pyplot(fig2)

fig3, ax3 = plt.subplots()
sns.scatterplot(x='Total_Coliform', y='Typhoid_Cases', hue='Contamination', data=df, ax=ax3)
st.pyplot(fig3)

# Heatmap for Diarrhea Cases
st.subheader("Village-wise Diarrhea Cases Heatmap")
heatmap_data = df.pivot_table(index='Village', values='Diarrhea_Cases')
fig4, ax4 = plt.subplots(figsize=(8,12))
sns.heatmap(heatmap_data, annot=True, fmt=".0f", cmap="Reds", ax=ax4)
st.pyplot(fig4)
