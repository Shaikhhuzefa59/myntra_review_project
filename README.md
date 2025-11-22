🚀 Project Title & Tagline
========================
### Myntra Review Scrapper 🛍️
#### "Scrape Myntra reviews with ease and generate insightful reports" 📊

📖 Description
-------------
Myntra Review Scrapper is a Python-based web scraping project that extracts reviews from Myntra, a popular Indian e-commerce website. The project utilizes Flask, Selenium, and BeautifulSoup to scrape reviews, while Streamlit is used to create interactive dashboards for data analysis. The project also leverages MongoDB to store and manage the scraped data.

The primary goal of this project is to provide a comprehensive review scraping and analysis tool for Myntra products. With this project, users can easily scrape reviews for specific products, store them in a database, and generate insightful reports using interactive dashboards. The project is designed to be scalable, efficient, and easy to use.

The project consists of multiple components, including a scraper, a database connector, and a dashboard generator. The scraper is responsible for extracting reviews from Myntra, while the database connector handles data storage and retrieval. The dashboard generator creates interactive visualizations to help users analyze the scraped data. Overall, Myntra Review Scrapper is a powerful tool for anyone looking to analyze Myntra reviews and gain valuable insights into customer preferences and trends.

📖 Additional Details
-------------
The project is built using a modular approach, with each component designed to be independent and reusable. This allows for easy maintenance, updates, and customization. The project also includes a robust error handling system, which ensures that any issues or exceptions are properly handled and logged.

The project's database connector uses MongoDB, a popular NoSQL database, to store and manage the scraped data. This allows for efficient data retrieval and analysis, as well as scalability to handle large amounts of data. The dashboard generator uses Streamlit, a popular Python library for creating interactive dashboards, to create visualizations and reports.

📖 Technical Overview
-------------
From a technical perspective, the project uses a combination of Python libraries and frameworks to achieve its goals. The scraper uses Selenium and BeautifulSoup to extract reviews from Myntra, while the database connector uses the `pymongo` library to interact with MongoDB. The dashboard generator uses Streamlit to create interactive visualizations.

Overall, Myntra Review Scrapper is a complex and powerful project that requires a range of technical skills and expertise. However, with its modular design and robust error handling system, it is also highly maintainable and scalable.

✨ Features
---------

Here are some of the key features of Myntra Review Scrapper:

1. **Review Scraping**: Extract reviews from Myntra using Selenium and BeautifulSoup.
2. **Data Storage**: Store scraped data in a MongoDB database using the `pymongo` library.
3. **Dashboard Generation**: Create interactive dashboards using Streamlit to analyze scraped data.
4. **Error Handling**: Robust error handling system to handle any issues or exceptions.
5. **Modular Design**: Modular design allows for easy maintenance, updates, and customization.
6. **Scalability**: Scalable design allows for handling large amounts of data.
7. **Interactive Visualizations**: Create interactive visualizations to help users analyze scraped data.
8. **Customizable**: Customizable dashboard and report generation to meet specific user needs.

🧰 Tech Stack Table
------------------

| Component | Technology |
| --- | --- |
| Frontend | Streamlit |
| Backend | Flask |
| Database | MongoDB |
| Web Scraping | Selenium, BeautifulSoup |
| Data Analysis | Pandas, Plotly |
| Error Handling | Custom Exception Handling |

📁 Project Structure
---------------------

Here is an overview of the project structure:

* `app.py`: Main application file that runs the Streamlit dashboard.
* `generate_analysis.py`: File that generates analysis and reports using scraped data.
* `generate_data_report.py`: File that generates data reports using scraped data.
* `scrape.py`: File that contains the review scraping logic.
* `exception.py`: File that contains custom exception handling logic.
* `cloud_io.py`: File that contains database connection and data storage logic.
* `constants.py`: File that contains constants and configuration settings.
* `database_connect.py`: File that contains database connection logic.
* `src/`: Directory that contains all source code files.
* `tests/`: Directory that contains test files.

⚙️ How to Run
--------------

To run the project, follow these steps:

1. **Install Dependencies**: Install all required dependencies using `pip install -r requirements.txt`.
2. **Set up MongoDB**: Set up a MongoDB database and update the `MONGO_URL_KEY` constant in `constants.py`.
3. **Run the Scraper**: Run the scraper using `python scrape.py`.
4. **Run the Dashboard**: Run the dashboard using `streamlit run app.py`.
5. **Generate Analysis**: Generate analysis and reports using `python generate_analysis.py`.

🧪 Testing Instructions
-----------------------

To test the project, follow these steps:

1. **Run Unit Tests**: Run unit tests using `pytest tests/`.
2. **Run Integration Tests**: Run integration tests using `pytest tests/integration/`.
3. **Test the Scraper**: Test the scraper by running `python scrape.py` and verifying that reviews are scraped correctly.
4. **Test the Dashboard**: Test the dashboard by running `streamlit run app.py` and verifying that the dashboard is displayed correctly.

📸 Screenshots
--------------

Here are some screenshots of the project:

* **Dashboard**: ![Dashboard Screenshot](https://via.placeholder.com/300)
* **Analysis Report**: ![Analysis Report Screenshot](https://via.placeholder.com/300)
* **Scraped Data**: ![Scraped Data Screenshot](https://via.placeholder.com/300)

📦 API Reference
-----------------

Here is an overview of the API endpoints:

* **/scrape**: Endpoint that triggers the review scraping process.
* **/dashboard**: Endpoint that displays the interactive dashboard.
* **/analysis**: Endpoint that generates analysis and reports.

👤 Author
-------

* **Huzaifa Wahed Patel**: [patilhuzaifa@gmail.com](mailto:patilhuzaifa@gmail.com)

📝 License
-------

* **MIT License**: This project is licensed under the MIT License. See `LICENSE` for details.