import streamlit as st
import pandas as pd
import plotly.express as px
import os


class DashboardGenerator:
    def __init__(self, data: pd.DataFrame):
        self.data = data.copy()

    def _prepare(self):
        # Normalize column names and convert types safely
        if 'Over_All_Rating' in self.data.columns:
            self.data['Over_All_Rating'] = pd.to_numeric(self.data['Over_All_Rating'], errors='coerce')
        if 'Rating' in self.data.columns:
            self.data['Rating'] = pd.to_numeric(self.data['Rating'], errors='coerce')
        if 'Price' in self.data.columns:
            # remove currency symbol and commas if present
            self.data['Price'] = self.data['Price'].astype(str).str.replace('₹', '', regex=False).str.replace(',', '', regex=False)
            self.data['Price'] = pd.to_numeric(self.data['Price'], errors='coerce')
        # ensure 'Product Name' exists (tolerate common misspellings)
        if 'Product Name' not in self.data.columns and 'Prodcut Name' in self.data.columns:
            self.data.rename(columns={'Prodcut Name': 'Product Name'}, inplace=True)

    def display_general_info(self):
        st.header('General Information')
        self._prepare()

        if 'Product Name' not in self.data.columns or 'Over_All_Rating' not in self.data.columns:
            st.warning('Required columns `Product Name` or `Over_All_Rating` not found in dataset.')
            return

        # average rating per product (bar chart)
        product_ratings = (
            self.data.groupby('Product Name', as_index=False)['Over_All_Rating']
            .mean()
            .dropna()
        )

        if product_ratings.empty:
            st.info('No rating data available to plot.')
            return

        fig_bar = px.bar(
            product_ratings,
            x='Product Name',
            y='Over_All_Rating',
            title='Average Rating by Product',
            color='Product Name',
            color_discrete_sequence=px.colors.qualitative.Bold
        )
        fig_bar.update_xaxes(title='Product Name')
        fig_bar.update_yaxes(title='Average Rating')
        st.plotly_chart(fig_bar, use_container_width=True)

    def display_product_sections(self):
        st.header('Product Sections')
        self._prepare()

        if 'Product Name' not in self.data.columns:
            st.warning('`Product Name` column not found.')
            return

        product_names = self.data['Product Name'].dropna().unique()

        if len(product_names) == 0:
            st.info('No products found in dataset.')
            return

        # Use expanders to avoid layout issues when many products exist
        for product_name in product_names:
            product_data = self.data[self.data['Product Name'] == product_name]
            with st.expander(f'{product_name} ({len(product_data)} reviews)'):
                avg_price = product_data['Price'].mean() if 'Price' in product_data.columns else None
                if pd.notna(avg_price):
                    st.markdown(f'💰 Average Price: ₹{avg_price:.2f}')

                avg_rating = product_data['Over_All_Rating'].mean() if 'Over_All_Rating' in product_data.columns else None
                if pd.notna(avg_rating):
                    st.markdown(f'⭐ Average Rating: {avg_rating:.2f}')

                # Top positive reviews
                if 'Rating' in product_data.columns and 'Comment' in product_data.columns:
                    positive_reviews = product_data[product_data['Rating'] >= 4.5].nlargest(5, 'Rating')
                    if not positive_reviews.empty:
                        st.subheader('Positive Reviews')
                        for _, row in positive_reviews.iterrows():
                            st.markdown(f"✨ Rating: {row.get('Rating', '')} - {row.get('Comment', '')}")

                    negative_reviews = product_data[product_data['Rating'] <= 2].nsmallest(5, 'Rating')
                    if not negative_reviews.empty:
                        st.subheader('Negative Reviews')
                        for _, row in negative_reviews.iterrows():
                            st.markdown(f"💢 Rating: {row.get('Rating', '')} - {row.get('Comment', '')}")

                    # Rating counts
                    rating_counts = product_data['Rating'].value_counts().sort_index(ascending=False)
                    if not rating_counts.empty:
                        st.subheader('Rating counts')
                        for rating, count in rating_counts.items():
                            st.write(f'🔹 Rating {rating} count: {count}')
                else:
                    st.info('No `Rating` or `Comment` columns available for detailed review display.')

