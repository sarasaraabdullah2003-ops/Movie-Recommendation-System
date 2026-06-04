import streamlit as st
import pickle

# إعداد الصفحة
st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# CSS مخصص
st.markdown("""
<style>
.main {
    background-color: #0E1117;
}

.big-title {
    text-align: center;
    color: #FF4B4B;
    font-size: 50px;
    font-weight: bold;
}

.sub-title {
    text-align: center;
    color: white;
    font-size: 20px;
}

.movie-box {
    background-color: #1E1E1E;
    padding: 20px;
    border-radius: 15px;
    margin: 10px;
    text-align: center;
    color: white;
    font-size: 18px;
    box-shadow: 0px 4px 10px rgba(255,75,75,0.4);
}
</style>
""", unsafe_allow_html=True)

# تحميل البيانات
movies = pickle.load(open('movies.pkl', 'rb'))
similarity = pickle.load(open('similarity.pkl', 'rb'))

# دالة التوصية
def recommend(movie):

    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movies_list:
        recommended_movies.append(
            movies.iloc[i[0]].title
        )

    return recommended_movies

# العنوان
st.markdown(
    '<p class="big-title">🎬 Movie Recommendation System</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">Find movies similar to your favorite movie</p>',
    unsafe_allow_html=True
)

st.divider()

# اختيار الفيلم
selected_movie = st.selectbox(
    "Choose a Movie",
    movies['title'].values
)

# زر التوصية
if st.button("🚀 Recommend Movies"):

    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")

    col1, col2, col3, col4, col5 = st.columns(5)

    cols = [col1, col2, col3, col4, col5]

    for col, movie in zip(cols, recommendations):
        with col:
            st.markdown(
                f"""
                <div class="movie-box">
                🎥<br><br>
                {movie}
                </div>
                """,
                unsafe_allow_html=True
            )

st.divider()

st.caption("Built with Python, Scikit-Learn, NLP, and Streamlit")
