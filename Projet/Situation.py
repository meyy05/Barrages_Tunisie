#!/usr/bin/env python
# coding: utf-8

# In[7]:


import pandas as pd
import plotly.express as px

# Charger les données
df = pd.read_csv('Barrages_tn.csv')
df.dtypes


# In[23]:


fig = px.scatter_geo(df,
                     lat="Latitude",                # Latitude de chaque barrage
                     lon="Longitude",               # Longitude de chaque barrage
                     hover_name="nom_barrage",      # Nom du barrage au survol
                     color="taux_remplissage",      # Couleur en fonction du taux de remplissage
                     color_continuous_scale="Viridis",  # Palette de couleurs
                     title="Situations des Barrages en Tunisie",
                     projection="mercator",        # Projection géographique
                     scope="africa",               # Définir la portée pour la Tunisie
                     template="plotly_dark",       # Thème de la carte
                     hover_data=["taux_remplissage", "capacite_totale_actuelle", "stock_actuel"])  # Données supplémentaires au survol

# Améliorer l'apparence en zoomant sur la Tunisie
fig.update_geos(
    visible=True,
    projection_type="mercator",
    scope="africa",
    lataxis_range=[32, 38],   # Limiter la latitude pour zoomer sur la Tunisie
    lonaxis_range=[7, 13],    # Limiter la longitude pour zoomer sur la Tunisie
    showland=True,            # Afficher les terres
    landcolor="lightgray",    # Couleur des terres
    showlakes=True,           # Afficher les lacs
    lakecolor="white",        # Couleur des lacs
    showcoastlines=True,      # Afficher les côtes
    coastlinecolor="black",   # Couleur des côtes
)

# Afficher la carte
fig.show()

import plotly.graph_objects as go

# Charger un fichier GeoJSON des régions de la Tunisie (assurez-vous d'avoir ce fichier)
with open('tn.json') as f:
    tunisia_regions = json.load(f)

# Créer la carte avec le fichier GeoJSON des régions
fig = go.Figure(go.Choropleth(
    z=df['taux_remplissage'],  # Valeurs à afficher sur la carte
    hoverinfo='location+z',     # Information au survol
    locations=df['nom_barrage'],
    locationmode='country names',
    geojson=tunisia_regions,    # Utiliser le GeoJSON pour les frontières des régions
    colorscale="Viridis",       # Palette de couleurs
))

fig.update_geos(
    visible=True,
    projection_type="mercator",
    lataxis_range=[32, 38],   # Limiter la latitude pour zoomer sur la Tunisie
    lonaxis_range=[7, 13],    # Limiter la longitude pour zoomer sur la Tunisie
    showland=True,            # Afficher les terres
    landcolor="lightgray",    # Couleur des terres
    showlakes=True,           # Afficher les lacs
    lakecolor="white",        # Couleur des lacs
    showcoastlines=True,      # Afficher les côtes
    coastlinecolor="black",   # Couleur des côtes
)

fig.show()


# In[21]:


import plotly.graph_objects as go

# Charger un fichier GeoJSON des régions de la Tunisie (assurez-vous d'avoir ce fichier)
with open('tn.json') as f:
    tunisia_regions = json.load(f)

# Créer la carte avec le fichier GeoJSON des régions
fig = go.Figure(go.Choropleth(
    z=df['taux_remplissage'],  # Valeurs à afficher sur la carte
    hoverinfo='location+z',     # Information au survol
    locations=df['nom_barrage'],
    locationmode='country names',
    geojson=tunisia_regions,    # Utiliser le GeoJSON pour les frontières des régions
    colorscale="Viridis",       # Palette de couleurs
))

fig.update_geos(
    visible=True,
    projection_type="mercator",
    lataxis_range=[32, 38],   # Limiter la latitude pour zoomer sur la Tunisie
    lonaxis_range=[7, 13],    # Limiter la longitude pour zoomer sur la Tunisie
    showland=True,            # Afficher les terres
    landcolor="lightgray",    # Couleur des terres
    showlakes=True,           # Afficher les lacs
    lakecolor="white",        # Couleur des lacs
    showcoastlines=True,      # Afficher les côtes
    coastlinecolor="black",   # Couleur des côtes
)

fig.show()


# In[31]:


import pandas as pd
import plotly.express as px
import json

# Load CSV file of dams
df = pd.read_csv('Barrages_tn.csv')

# Load GeoJSON file of Tunisian regions
with open('tn.json', 'r', encoding='utf-8') as f:
    geojson = json.load(f)

# Create map of dams
fig = px.scatter_geo(df,
                     lat="Latitude",
                     lon="Longitude",
                     hover_name="nom_barrage",
                     color="taux_remplissage",
                     color_continuous_scale="Viridis",
                     title="Situations des Barrages en Tunisie",
                     projection="mercator",
                     template="plotly_dark",
                     hover_data=["taux_remplissage", "capacite_totale_actuelle", "stock_actuel"])

# Add region boundaries
fig.update_geos(
    visible=True,
    projection_type="mercator",
    scope="africa",
    lataxis_range=[32, 38],
    lonaxis_range=[7, 13],
    showland=True,
    landcolor="lightgray",
    showlakes=True,
    lakecolor="white",
    showcoastlines=True,
    coastlinecolor="black",
    showsubunits=True,
    subunitcolor="gray",
    showcountries=True,
    countrycolor="gray",
    showframe=False,
    showrivers=True,
    rivercolor="blue"
)

# Show the figure
fig.show()


# In[33]:


import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import json
from datetime import datetime
import numpy as np

# Set page configuration
st.set_page_config(
    page_title="Situation des Barrages en Tunisie",
    page_icon="💧",
    layout="wide"
)

# Load data
@st.cache_data
def load_data():
    # Replace this with your actual data loading
    df = pd.read_csv('Barrages_tn.csv')
    
    # If your data doesn't have these columns, create some sample data
    if 'date' not in df.columns:
        df['date'] = datetime.now().strftime('%d/%m/%Y')
    if 'apports' not in df.columns:
        df['apports'] = np.random.uniform(0, 5, size=len(df))
    if 'lachers' not in df.columns:
        df['lachers'] = np.random.uniform(0, 10, size=len(df))
        
    return df

# Load GeoJSON for Tunisia
@st.cache_data
def load_geojson():
    try:
        with open('tn.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        st.warning("GeoJSON file not found. Map may not show regional boundaries.")
        return None

# Load data
df = load_data()
geojson = load_geojson()

# Get the most recent date or use today's date
latest_date = df['date'].max() if 'date' in df.columns else datetime.now().strftime('%d/%m/%Y')

# Calculate totals
latest_data = df[df['date'] == latest_date] if 'date' in df.columns else df
total_stock = latest_data['stock_actuel'].sum()
total_capacity = latest_data['capacite_totale_actuelle'].sum()
total_fill_rate = (total_stock / total_capacity * 100) if total_capacity > 0 else 0
total_inflow = latest_data['apports'].sum() if 'apports' in latest_data.columns else 0
total_outflow = latest_data['lachers'].sum() if 'lachers' in latest_data.columns else 0

# Title and date selector
col1, col2 = st.columns([3, 1])
with col1:
    st.title(f"Situation des barrages jusqu'au {latest_date}")
with col2:
    date_selector = st.date_input("Date", 
                             value=datetime.strptime(latest_date, '%d/%m/%Y') if '/' in latest_date else datetime.now(),
                             key="date_selector")
    selected_date_str = date_selector.strftime('%d/%m/%Y')

# Main layout: Map on left, Stats on right
col_map, col_stats = st.columns([6, 4])

# Create the map
with col_map:
    # Create map of dams
    fig_map = px.scatter_geo(df,
                         lat="Latitude",
                         lon="Longitude",
                         hover_name="nom_barrage",
                         size="capacite_totale_actuelle",  # Size points by capacity
                         color="taux_remplissage",
                         color_continuous_scale="Blues",
                         range_color=[0, 100],
                         title="Carte des Barrages en Tunisie",
                         projection="mercator",
                         template="plotly_white",
                         hover_data=["taux_remplissage", "capacite_totale_actuelle", "stock_actuel"])

    # Update map layout
    fig_map.update_geos(
        visible=True,
        projection_type="mercator",
        scope="africa",
        lataxis_range=[30, 38],  # Tunisia latitude range
        lonaxis_range=[7, 13],   # Tunisia longitude range
        showland=True,
        landcolor="lightgray",
        showcoastlines=True,
        coastlinecolor="black",
        showsubunits=True,
        subunitcolor="gray",
        showcountries=True,
        countrycolor="gray",
        showframe=False,
        showrivers=True,
        rivercolor="blue"
    )
    
    fig_map.update_layout(height=600, margin={"r":0,"t":30,"l":0,"b":0})
    st.plotly_chart(fig_map, use_container_width=True)

# Stats column
with col_stats:
    st.header(f"Situation des {len(latest_data)} barrages au {selected_date_str}")
    
    # Top dashboard with fill rate and storage
    col_pie, col_stats_detail = st.columns([1, 1])
    
    # Fill rate pie chart
    with col_pie:
        fig_pie = go.Figure(data=[go.Pie(
            labels=['Rempli', 'Disponible'],
            values=[total_fill_rate, 100-total_fill_rate],
            hole=.7,
            marker_colors=['#0052cc', '#add8e6']
        )])
        
        fig_pie.update_layout(
            annotations=[dict(text=f"{total_fill_rate:.2f}%", x=0.5, y=0.5, font_size=24, showarrow=False)],
            margin=dict(t=0, b=0, l=0, r=0),
            height=230,
            showlegend=False
        )
        
        st.subheader("Taux de remplissage")
        st.plotly_chart(fig_pie, use_container_width=True)
    
    # Storage stats
    with col_stats_detail:
        st.subheader("Stock")
        st.metric(label="Million m³", value=f"{total_stock:.2f}")
        
        st.markdown("---")
        
        st.metric(label="Capacité totale (Million m³)", value=f"{total_capacity:.2f}")
    
    # Inflow and outflow stats
    col_in, col_out = st.columns(2)
    
    with col_in:
        st.subheader("Apports")
        st.markdown("(Million m³)")
        st.markdown(f"<h1 style='text-align: center; color: #0047AB;'>{total_inflow:.2f}</h1>", unsafe_allow_html=True)
    
    with col_out:
        st.subheader("Lâchers")
        st.markdown("(Million m³)")
        st.markdown(f"<h1 style='text-align: center; color: #0047AB;'>{total_outflow:.2f}</h1>", unsafe_allow_html=True)
    
    # Stock variation chart
    st.markdown("---")
    st.subheader("Variation des Stocks")
    
    # Select a dam for the variation chart
    selected_dam = st.selectbox("Sélectionner un barrage", 
                               options=df['nom_barrage'].unique(),
                               index=0)
    
    # Generate sample historical data for demonstration
    # In a real application, you would use actual historical data
    months = ['Jan', 'Fév', 'Mars', 'Avr', 'Mai', 'Juin', 'Juil', 'Août', 'Sept', 'Oct', 'Nov', 'Déc']
    current_year_data = np.cumsum(np.random.normal(0, 0.3, size=len(months))) + 4.5
    previous_year_data = np.cumsum(np.random.normal(0, 0.3, size=len(months))) + 3
    
    # Create variation chart
    fig_variation = go.Figure()
    
    fig_variation.add_trace(go.Scatter(
        x=months, 
        y=current_year_data, 
        mode='lines', 
        name='Stock de l\'année en cours',
        line=dict(color='#00B5F7', width=3)
    ))
    
    fig_variation.add_trace(go.Scatter(
        x=months, 
        y=previous_year_data, 
        mode='lines', 
        name='Stock de l\'année précédente',
        line=dict(color='#004080', width=3)
    ))
    
    fig_variation.update_layout(
        xaxis_title="",
        yaxis_title="",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="center", x=0.5),
        margin=dict(l=0, r=0, t=0, b=0),
        height=250
    )
    
    st.write(f"du barrage : {selected_dam} (Année en Cours vs Année Précédente)")
    st.plotly_chart(fig_variation, use_container_width=True)

# Add a slider for time series animation if you have historical data
if len(df['date'].unique()) > 1:
    st.markdown("---")
    st.subheader("Évolution temporelle")
    
    date_slider = st.slider(
        "Faire glisser pour voir l'évolution dans le temps",
        min_value=0,
        max_value=100,
        value=100
    )

# Footer
st.markdown("---")
st.caption("© 2025 Données des barrages en Tunisie")


# In[ ]:




