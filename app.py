import streamlit as st
import pandas as pd
import plotly.express as px
import os
port = os.environ.get("PORT", 10000)

# Leer el archivo CSV
df = pd.read_csv('vehicles_us.csv')

# Título de la app
st.header('Explorador de Vehículos Usados en EE.UU.')

# Mostrar una vista previa de los datos
st.write("Vista previa de los datos:")
st.dataframe(df.head())

# Checkbox para mostrar histograma
if st.checkbox('Mostrar histograma del kilometraje'):
    fig = px.histogram(
        df,
        x="odometer",
        nbins=50,
        color="condition",
        title="Distribución del kilometraje por condición del vehículo",
        labels={"odometer": "Kilometraje (millas)", "count": "Número de vehículos"},
        template="plotly_dark"
    )

    fig.update_layout(
        bargap=0.2,
        title_font_size=22,
        xaxis_title_font_size=16,
        yaxis_title_font_size=16,
        legend_title="Condición",
        legend=dict(x=0.8, y=0.95)
    )

    st.plotly_chart(fig)



# Checkbox para mostrar diagrama de dispersión
if st.checkbox('Mostrar gráfico de dispersión precio vs. odómetro'):
    filtered_df = df[['model_year', 'price', 'type', 'odometer', 'model', 'condition']].dropna()

# Interactive Scatter Plot
    fig = px.scatter(
        filtered_df,
        x="model_year", 
        y="price",
        color="type",
        size="odometer",
        hover_data=["model", "condition", "manufacturer"],
        title="Vehicle Price by Age and Type",
        labels={
            "age": "Vehicle Age (Years)", 
            "price": "Price (USD)",
            "odometer": "Odometer (Miles)"
        },
        template="plotly_white" 
    )

    # Layout and axis range improvements
    fig.update_layout(
        title_font_size=22,
        xaxis_title_font_size=16,
        yaxis_title_font_size=16,
        legend_title="Vehicle Type",
        legend=dict(x=0.8, y=0.95),
        # Adjust X-axis range to exclude extreme 'age' values resulting from the -1 imputation
        xaxis_range=[-5, 50] 
    )

    st.plotly_chart(fig)


