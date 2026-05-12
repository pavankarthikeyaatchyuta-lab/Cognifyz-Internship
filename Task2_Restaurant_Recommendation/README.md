# Task 2: Restaurant Recommendation System

## Objective
Create a restaurant recommendation system based on user preferences.

## Approach
This task uses a **Content-Based Filtering** approach. 
1. **TF-IDF Vectorization**: The `Cuisines` feature is converted into a numerical matrix using TF-IDF (Term Frequency-Inverse Document Frequency) to evaluate the importance of each cuisine term relative to the entire dataset.
2. **Cosine Similarity**: We calculate the similarity score between every pair of restaurants based on their TF-IDF vectors.
3. **Ranking**: When a user inputs a restaurant they like, the system finds the top 20 most similar restaurants (by cosine similarity) and then sorts those top 20 by their `Aggregate rating` and total `Votes` to bubble the highest quality restaurants to the top.

## Streamlit Web Application (Bonus)
To make this recommendation engine usable and visually appealing, a full UI was built using `Streamlit`.

### Recommendation UI Screenshot
![Streamlit App Screenshot](streamlit_app.png)

## Files
- `Task2_Notebook.ipynb`: The Jupyter Notebook containing the end-to-end data processing and model logic.
- `app.py`: A Streamlit web application providing an interactive UI for the recommendation system.

## Live Demo / Deployment 🚀
*(Optional Advanced Boost)*
This Streamlit app is designed to be easily deployable to the cloud!
- **Streamlit Cloud**: [Live Demo Link](#) *(Replace with actual deployed URL if hosted)*
- **Render**: [Live Demo Link](#) *(Replace with actual deployed URL if hosted)*

## How to Run Locally
1. Ensure `dataset.csv` is inside the `../data/` directory.
2. Verify that `requirements.txt` is fully installed, ensuring you have **`streamlit`** and **`scikit-learn`**!
   ```bash
   pip install -r ../requirements.txt
   ```
3. Open a terminal and navigate to this folder (`Task2_Restaurant_Recommendation`).
4. Run the app:
   ```bash
   streamlit run app.py
   ```

## Results
- **Recommendation system generated personalized suggestions** by mathematically comparing cuisines using TF-IDF and Cosine Similarity.
- Sorting the initial similarity results by `Aggregate rating` and `Votes` successfully bubbled the highest quality restaurants to the top of the recommendation list.

## Business Insights
Implementing an engine like this on an actual food delivery app increases user retention by eliminating "decision fatigue" and reliably suggesting high-quality alternatives when a user's favorite restaurant is closed.

## Future Improvements
- Upgrade to a *Hybrid Recommendation System* by incorporating Collaborative Filtering (if user-level rating data becomes available).
- Integrate deep learning recommendation models.
- Connect with a real-time restaurant API to check if a recommended restaurant is currently open or delivering.
