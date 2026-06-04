🎬 Movie Recommendation System

Overview

This project is a Content-Based Movie Recommendation System built using Python and Machine Learning techniques.

The system recommends movies similar to a selected movie by analyzing movie metadata such as genres, keywords, cast, crew, and movie overviews.

The goal of this project is to demonstrate how recommendation engines work behind modern streaming platforms.

---

Dataset

TMDB 5000 Movie Dataset

Files used:

- tmdb_5000_movies.csv
- tmdb_5000_credits.csv

---

Project Workflow

1. Data Collection

- Loaded movie and credits datasets.
- Merged both datasets using movie titles.

2. Data Cleaning

- Selected important features:
  - Genres
  - Keywords
  - Overview
  - Cast
  - Crew
- Removed missing values.

3. Feature Engineering

- Extracted genres and keywords.
- Selected top cast members.
- Extracted movie directors.
- Combined all information into a single feature called Tags.

4. Text Processing

- Converted text data into numerical vectors using CountVectorizer.
- Removed common English stop words.

5. Similarity Calculation

- Applied Cosine Similarity to measure movie similarity.

6. Recommendation Engine

- Built a recommendation function that returns the top 5 most similar movies.

7. Web Application

- Developed a simple interactive web application using Streamlit.

---

Technologies Used

- Python
- Pandas
- NumPy
- Scikit-Learn
- NLP
- CountVectorizer
- Cosine Similarity
- Streamlit
- Matplotlib

---

Skills Demonstrated

- Data Cleaning
- Feature Engineering
- Natural Language Processing
- Recommendation Systems
- Machine Learning
- Data Visualization
- Web App Development

---

Example

Input:
Avatar

Output:

- Guardians of the Galaxy
- John Carter
- Star Trek
- Jupiter Ascending
- Interstellar

---

Future Improvements

- Add movie posters
- Add movie ratings
- Deploy online
- Improve recommendation accuracy

---

Author

Management Information Systems Student

Passionate about Data Science, Machine Learning, and Artificial Intelligence.
