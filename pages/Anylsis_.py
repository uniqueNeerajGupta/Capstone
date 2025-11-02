import streamlit as st
import pickle
import pandas as pd

# ------------------------
# Page Config
# ------------------------
st.set_page_config(page_title="🏠 Real Estate Recommender", page_icon="🏘️", layout="wide")

# ------------------------
# Access Control
# ------------------------
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.warning("⚠️ Please login from the main page to access this section.")
    st.stop()

# ------------------------
# Load Pickled Data
# ------------------------
with open("recommender_data.pkl", "rb") as file:
    data = pickle.load(file)

cosine_sim1 = data["cosine_sim1"]
cosine_sim2 = data["cosine_sim2"]
cosine_sim3 = data["cosine_sim3"]
location_df_normalized = data["location_df_normalized"]

# ------------------------
# Define Recommendation Function
# ------------------------
def recommend_properties_with_scores(property_name, top_n=10):
    cosine_sim_matrix = 30 * cosine_sim1 + 20 * cosine_sim2 + 8 * cosine_sim3
    sim_scores = list(enumerate(cosine_sim_matrix[location_df_normalized.index.get_loc(property_name)]))
    sorted_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)
    top_indices = [i[0] for i in sorted_scores[1:top_n + 1]]
    top_scores = [i[1] for i in sorted_scores[1:top_n + 1]]
    top_properties = location_df_normalized.index[top_indices].tolist()

    recommendations_df = pd.DataFrame({
        'PropertyName': top_properties,
        'SimilarityScore': [round(score, 3) for score in top_scores]
    })
    return recommendations_df

# ------------------------
# Main UI
# ------------------------
st.markdown("<h1 style='text-align:center; color:#4CAF50;'>🏘️ Real Estate Recommendation System</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:gray;'>Find properties similar to the one you like!</p>", unsafe_allow_html=True)
st.write("---")

col1, col2 = st.columns([2, 1])

with col1:
    property_name = st.selectbox(
        "🏡 Select a Property to Find Similar Ones:",
        location_df_normalized.index.tolist()
    )

with col2:
    top_n = st.slider("🔢 Number of Recommendations", 3, 15, 5)

st.write("")
btn = st.button("✨ Get Recommendations")

if btn:
    recommendations = recommend_properties_with_scores(property_name, top_n)

    st.success(f"🎯 Top {top_n} Recommended Properties similar to **{property_name}**:")

    # Display as interactive cards
    for i, row in recommendations.iterrows():
        st.markdown(
            f"""
            <div style="background-color:#f9f9f9; border-radius:15px; padding:15px; margin:10px 0;
                        box-shadow:0 2px 5px rgba(0,0,0,0.1);">
                <h4 style="color:#2E8B57;">🏠 {row['PropertyName']}</h4>
                <p style="color:gray;">💠 Similarity Score: <b>{row['SimilarityScore']}</b></p>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("---")
    st.markdown("<h5 style='color:gray;'>🔍 Tip: Try different properties to explore new recommendations!</h5>", unsafe_allow_html=True)
