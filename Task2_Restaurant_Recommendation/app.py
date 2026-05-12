import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

# Set page config
st.set_page_config(page_title="Restaurant Recommender", page_icon="🍽️", layout="wide")

# Custom CSS for styling
st.markdown("""
<style>
    .reportview-container {
        background: #f0f2f6;
    }
    .big-font {
        font-size:20px !important;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

st.title("🍽️ AI Restaurant Recommendation System")
st.write("Welcome! Select a restaurant you like, and we will recommend similar places based on cuisines and ratings.")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv('../data/dataset.csv')
    df['Cuisines'] = df['Cuisines'].fillna('Unknown')
    return df

df = load_data()

# Prepare Recommender
@st.cache_resource
def build_recommender(df):
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(df['Cuisines'])
    cosine_sim = linear_kernel(tfidf_matrix, tfidf_matrix)
    indices = pd.Series(df.index, index=df['Restaurant Name']).drop_duplicates()
    return cosine_sim, indices

cosine_sim, indices = build_recommender(df)

# Sidebar for user input
st.sidebar.header("Find Recommendations")
restaurant_list = df['Restaurant Name'].unique().tolist()
selected_restaurant = st.sidebar.selectbox("Choose a restaurant you like:", sorted(restaurant_list))
num_recommendations = st.sidebar.slider("Number of recommendations:", 5, 20, 10)

def get_recommendations(title, cosine_sim=cosine_sim, top_n=10):
    if title not in indices:
        return pd.DataFrame()
        
    idx = indices[title]
    if isinstance(idx, pd.Series):
        idx = idx.iloc[0]

    sim_scores = list(enumerate(cosine_sim[idx]))
    sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    sim_scores = sim_scores[1:(top_n*2)+1] 
    restaurant_indices = [i[0] for i in sim_scores]

    recommendations = df.iloc[restaurant_indices].copy()
    recommendations = recommendations.sort_values(by=['Aggregate rating', 'Votes'], ascending=[False, False])
    
    return recommendations.head(top_n)[['Restaurant Name', 'Cuisines', 'City', 'Average Cost for two', 'Aggregate rating', 'Votes']]

if st.sidebar.button("Recommend!"):
    with st.spinner('Finding the best restaurants for you...'):
        recs = get_recommendations(selected_restaurant, top_n=num_recommendations)
        
    if not recs.empty:
        st.success(f"Top {num_recommendations} recommendations similar to **{selected_restaurant}**:")
        
        # Display as a pretty dataframe
        st.dataframe(recs.style.highlight_max(subset=['Aggregate rating'], color='lightgreen'), use_container_width=True)
        
        # Optional: Bar chart of ratings
        st.subheader("Ratings Overview")
        st.bar_chart(data=recs.set_index('Restaurant Name')['Aggregate rating'])
    else:
        st.error("Could not find recommendations for this restaurant.")
