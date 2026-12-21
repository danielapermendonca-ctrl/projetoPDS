# READ ME FILE

## 1. Group members

**Group 10**

Ana Sofia Cordeiro - 20251339

Daniela Mendonça - 20251344

Francisca Sousa - 20251342

Sheila Manuel - 20251296

## 2. Datasets

All datasets are stored in the datasets folder.

- **artist_streams** - original dataset.
- **artist_streams_clean** - cleaned dataset, without duplicates or missing values.
- **artist_streams_coordinates** - adds 4 new variables, Wikipedia links, "Longitude", "Latitude" and "Birthplace".
- **artist_streams_full** - adds, through web scraping, the top 3 Spotify songs of each artist (name, streams and YouTube link) and the artist's image.
## 3. Information of each notebook
### 3.1. Dataset Cleaning

This notebook prepares the original dataset, *artist_streams.csv*, for the analysis. The original file is not modified, all the transformations are applied to a copy, which is then exported as a new file. The following steps were carried out:
* Initial analysis of the dataset
* Removal of constant features
* Removal of duplicated and empty rows
* Treatment of missing values
* Change of data types to reduce memory usage
* Export of the clean dataset as a new dataset
### 3.2. Dataset Analysis

This notebook answers the project questions using the clean dataset, *artist_streams_clean.csv*:
* **Question 2:** number of unique artists, most common genre, country of origin and primary languages.
* **Question 3:** oldest and most recent updates of the data, and artists with out-of-date stream counts.
* **Question 4:** impact of career length on total streams, and the top 5 artists that benefit the most from collaborations.
* **Question 5:** three additional insights about where the streams come from, the relation between countries and genres, and the relation between sex, artist type and genre.

Each answer is supported by visualisations made with Matplotlib and Plotly, followed by a conclusion.
### 3.3. Building Interactive Maps

This notebook starts with **web scraping** to collect the Wikipedia links, birthplace of each artist and its coordinates (latitude and longitude). 

With these coordinates, **interactive maps** were built to show where the artists come from and how streams and genres are distributed across the world.

The Wikipedia links will be used later on in the Streamlit application. 


All this information is saved in a new dataset, *artist_streams_coordinates.csv*, so it can be used without repeating the web scraping, which takes a long time to run (approximately 40 minutes).
### 3.4. Data Science In Action

This notebook is the first part of the creative component of the project.

It uses **web scraping** with Selenium and BeautifulSoup to collect, for each of the 500 artists:
* the 3 most listened songs on **Spotify** and their number of streams;
* the link to the **YouTube** music video of each of these songs;
* the link to the artist's image on Spotify.

All this information is saved in a new dataset, *artist_streams_full.csv*, so the application can use it directly without repeating the web scraping, which takes a long time to run (approximately 3 hours).
### 3.5. Streamlit application

The file, *5_Creative_Part_Streamlit.py*, contains the code of the creative part of the project: a **Streamlit** web application that uses two datasets. From *artist_streams_full.csv*, it takes the artist's photo, the top 3 songs, their number of streams on Spotify and the links to the YouTube music videos. From *artist_streams_coordinates.csv*, it only takes the link of the artist's Wikipedia page.

The user can:
* **search** for an artist and see their top 3 songs, with their streams and YouTube music videos;
* **answer a short questionnaire** (genre, language, country, artist type, sex, era and type of recommendation) and get **3 artist recommendations**, based on the artists available in the dataset;
* open the **profile** of each artist, with total streams, ranking position and the top 3 music videos;
* click on the artist's photo to open their **Wikipedia page**.

To make the application available online, an account was created on **Streamlit Community Cloud** and connected to the group's **GitHub** repository, where the code and the datasets are stored. The application was then deployed from that repository, so anyone can open it through the link, without installing anything. Whenever the code is updated on GitHub, the online application is also updated.

The app can be opened through the link:

**https://creative-part-project.streamlit.app/**
## 4. How to run the project

The notebooks should be run in order, since each one uses the datasets created by the previous ones. All datasets are stored in the `datasets` folder.

In notebooks 3 and 4, the web scraping cells take a long time to run (around 40 minutes and 3 hours, respectively), so they were turned into comments. Since their results are already saved in the datasets, the notebooks can be run from start to finish without repeating the web scraping.
## 5. Packages


pandas         : 3.0.5

numpy          : 2.5.2

matplotlib     : 3.11.2

plotly         : 7.1.0

selenium       : 4.53.0

beautifulsoup4 : 4.15.0

streamlit      : 1.68.0
## 6. External sources

**Data**
- Wikipedia: https://en.wikipedia.org (artists' birthplaces, coordinates and Wikipedia links)
- Spotify: https://open.spotify.com (top 3 songs, number of streams and artist images)
- YouTube: https://www.youtube.com (music video links)

**Tools**
- Streamlit: https://docs.streamlit.io (creative part application)
- Streamlit Community Cloud: https://streamlit.io/cloud (online deployment)
- Beautiful Soup: https://www.crummy.com/software/BeautifulSoup/bs4/doc/ (web scraping)
