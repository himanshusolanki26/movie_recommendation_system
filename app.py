import streamlit as st
import joblib
import pandas as pd

# Load data
movies = joblib.load("movie_list.pkl")
df = joblib.load("df.pkl")

def recommend(movie):
    return df["title"].sample(10).tolist()  # 10 recommendations

# CSS for modern UI
st.markdown("""
<style>
body, .main {
    background: linear-gradient(135deg, #f7cac9 0%, #92a8d1 100%);
}
/* Sidebar styling */
[data-testid="stSidebar"] {
    background: linear-gradient(135deg, #FFB347 0%, #FF4B4B 100%);
    color: white;
    border-radius: 12px;
    padding: 20px;
}
[data-testid="stSidebar"] h2 {
    color: white;
    font-size: 24px;
    font-weight: bold;
    text-align: center;
    margin-bottom: 20px;
}
.stSelectbox>div>div>div>select {
    background: #fff;
    color: #FF4B4B;
    font-weight: bold;
    border-radius: 12px;
    padding: 8px;
}
.stButton>button {
    background: linear-gradient(90deg, #FF4B4B 40%, #FFB347 100%);
    color: white;
    font-size: 18px;
    border-radius: 12px;
    padding: 10px 24px;
    transition: 0.3s;
    box-shadow: 0 4px 12px #ddd;
    width: 100%;
}
.stButton>button:hover {
    background: linear-gradient(90deg, #FFB347 40%, #FF4B4B 100%);
    transform: scale(1.05);
}
/* Movie cards */
.movie-card {
    background: linear-gradient(120deg, #fff 60%, #f7cac9 100%);
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 6px 20px rgba(0,0,0,0.2);
    text-align: center;
    transition: 0.3s;
    margin-bottom: 12px;
}
.movie-card:hover {
    box-shadow: 0 12px 28px rgba(255, 179, 71,0.6);
    transform: translateY(-6px) scale(1.05);
}
.emoji {
    font-size: 32px;
    animation: bounce 1.2s infinite;
}
@keyframes bounce {
    0%, 100% { transform: translateY(0);}
    50% { transform: translateY(-10px);}
}
.movie-title {
    color:#FF4B4B;
    font-weight:bold;
    font-size:18px;
    margin:8px 0;
}
.movie-rating {
    font-size:16px;
    color:#555;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.markdown("<h2>🎬 Select Your Movie</h2>", unsafe_allow_html=True)
selected_movie = st.sidebar.selectbox("Choose a movie:", movies)
recommend_button = st.sidebar.button("🔮 Recommend")

# Main page
st.markdown("<h1 style='text-align:center; color:#FF4B4B;'>🎬 <span class='emoji'>🍿</span> Movie Recommendation System <span class='emoji'>🎥</span></h1>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)

# Show recommendations in grid layout
if recommend_button:
    recommendations = recommend(selected_movie)
    st.markdown(f"## <span style='color:#FF4B4B;'>✨ Recommended Movies for: {selected_movie}</span>", unsafe_allow_html=True)
    
    # Grid: 2 rows, 5 columns each (for 10 movies)
    for i in range(0, len(recommendations), 5):
        cols = st.columns(5)
        for j, rec in enumerate(recommendations[i:i+5]):
            with cols[j]:
                st.markdown(f"""
                <div class="movie-card">
                    <span class="emoji">🎬</span>
                    <div class="movie-title">{rec}</div>
                    <div class="movie-rating">⭐ Recommended for you!</div>
                </div>
                """, unsafe_allow_html=True)
