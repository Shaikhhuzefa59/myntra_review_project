import streamlit as st
import os
import pandas as pd

from src.data_report.generate_data_report import DashboardGenerator


st.set_page_config(page_title='Generate Analysis')
st.title('Data Report / Analysis')


def load_data():
    # Prefer an in-memory dataframe if the app stored one in session
    if 'scrapped_data' in st.session_state:
        df = st.session_state['scrapped_data']
        if isinstance(df, pd.DataFrame):
            return df

    # Fall back to a CSV placed at project root
    csv_path = os.path.join(os.getcwd(), 'data.csv')
    if os.path.exists(csv_path):
        try:
            return pd.read_csv(csv_path)
        except Exception as e:
            st.error(f'Failed to read `data.csv`: {e}')
            return None

    return None


df = load_data()

if df is None:
    st.info('No dataset found. Run the scraper (Home) or upload a CSV below to generate the report.')
    uploaded = st.file_uploader('Upload CSV for analysis', type=['csv'])
    if uploaded is not None:
        try:
            df = pd.read_csv(uploaded)
        except Exception as e:
            st.error(f'Error reading uploaded file: {e}')

if df is not None:
    gen = DashboardGenerator(df)
    gen.display_general_info()
    gen.display_product_sections()
import pandas as pd
import streamlit as st 
from src.cloud_io import MongoIO
from src.constants import SESSION_PRODUCT_KEY
from src.utils import fetch_product_names_from_cloud
from src.data_report.generate_data_report import DashboardGenerator

mongo_con = MongoIO()


def create_analysis_page(review_data: pd.DataFrame):
    if review_data is not None:

        st.dataframe(review_data)
        if st.button("Generate Analysis"):
            dashboard = DashboardGenerator(review_data)

            # Display general information
            dashboard.display_general_info()

            # Display product-specific sections
            dashboard.display_product_sections()


try:

    if st.session_state.data:
        data = mongo_con.get_reviews(product_name=st.session_state[SESSION_PRODUCT_KEY])
        create_analysis_page(data)

    else:
        with st.sidebar:
            st.markdown("""
            No Data Available for analysis. Please Go to search page for analysis.
            """)
except AttributeError:
    product_name = None
    st.markdown(""" # No Data Available for analysis.""")

