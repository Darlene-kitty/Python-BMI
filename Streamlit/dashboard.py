import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import time

df=pd.read_csv("bank.csv")
st.set_page_config(page_title="Bank Marketing", page_icon="✅", layout="wide")


st.title("Real time Data Analytics with Streamlit")