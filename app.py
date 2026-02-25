import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(layout="wide", page_title="Professional Analytics Dashboard")

# ==============================
# SAMPLE DATA GENERATION
# ==============================
np.random.seed(42)

rows = 500

df = pd.DataFrame({
    "user_id": np.random.randint(1000,3000,rows),
    "source": np.random.choice(["Organic","Paid","Direct","Social","Referral"],rows),
    "country": np.random.choice(["India","USA","UK","Canada","Germany"],rows),
    "device": np.random.choice(["Desktop","Mobile","Tablet"],rows),
    "page": np.random.choice(["Home","Products","Checkout","Contact","Blog"],rows),
    "session": np.random.randint(1,5,rows),
    "conversion": np.random.choice([0,1],rows,p=[0.75,0.25]),
    "new_user": np.random.choice(["New","Returning"],rows,p=[0.6,0.4])
})

# ==============================
# SIDEBAR
# ==============================
page = st.sidebar.radio("📌 Select Page",
["Overview","Traffic Analysis","Behaviour","Conversions"])

# ==============================
# OVERVIEW PAGE
# ==============================
if page=="Overview":

    st.title("📊 Overview Dashboard")

    total_users = df["user_id"].nunique()
    sessions = df["session"].sum()
    conversions = df["conversion"].sum()
    engagement = round((conversions/sessions)*100,2)

    col1,col2,col3,col4 = st.columns(4)

    col1.metric("Total Users", total_users)
    col2.metric("Sessions", sessions)
    col3.metric("Conversions", conversions)
    col4.metric("Engagement Rate", f"{engagement}%")

    st.divider()

    fig1 = px.pie(df, names="source", title="Traffic Source Distribution")
    fig2 = px.bar(df.groupby("country").size().reset_index(name="Users"),
                  x="country",y="Users",title="Users by Country")

    col5,col6 = st.columns(2)
    col5.plotly_chart(fig1,use_container_width=True)
    col6.plotly_chart(fig2,use_container_width=True)

# ==============================
# TRAFFIC ANALYSIS
# ==============================
elif page=="Traffic Analysis":

    st.title("🚦 Traffic Analysis")

    fig1 = px.bar(df.groupby("source").size().reset_index(name="Users"),
                  x="source",y="Users",title="Users by Source")

    fig2 = px.pie(df,names="new_user",title="New vs Returning Users")

    fig3 = px.bar(df.groupby("country").size().reset_index(name="Users"),
                  x="country",y="Users",title="Top Countries")

    st.plotly_chart(fig1,use_container_width=True)

    col1,col2 = st.columns(2)
    col1.plotly_chart(fig2,use_container_width=True)
    col2.plotly_chart(fig3,use_container_width=True)

# ==============================
# BEHAVIOUR PAGE
# ==============================
elif page=="Behaviour":

    st.title("🧭 User Behaviour")

    fig1 = px.bar(df.groupby("page").size().reset_index(name="Views"),
                  x="page",y="Views",title="Top Pages")

    fig2 = px.bar(df.groupby("device").size().reset_index(name="Users"),
                  x="device",y="Users",title="Device Performance")

    st.plotly_chart(fig1,use_container_width=True)
    st.plotly_chart(fig2,use_container_width=True)

    st.info("User Journey Example: Home → Products → Checkout → Conversion")

# ==============================
# CONVERSION PAGE
# ==============================
elif page=="Conversions":

    st.title("💰 Conversion Analysis")

    conv_channel = df[df["conversion"]==1].groupby("source").size().reset_index(name="Conversions")

    fig1 = px.bar(conv_channel,x="source",y="Conversions",
                  title="Conversions by Channel")

    fig2 = px.pie(df[df["conversion"]==1],names="device",
                  title="Conversions by Device")

    st.plotly_chart(fig1,use_container_width=True)
    st.plotly_chart(fig2,use_container_width=True)

    rate = round((df["conversion"].sum()/len(df))*100,2)
    st.metric("Overall Conversion Rate", f"{rate}%")