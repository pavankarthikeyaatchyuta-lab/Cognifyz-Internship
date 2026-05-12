# Cognifyz Machine Learning Internship Projects 🚀

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/scikit--learn-%23F7931E.svg?style=for-the-badge&logo=scikit-learn&logoColor=white)
![XGBoost](https://img.shields.io/badge/XGBoost-1D9D58?style=for-the-badge)
![Plotly](https://img.shields.io/badge/Plotly-%233F4F75.svg?style=for-the-badge&logo=plotly&logoColor=white)

Welcome to the central repository for my Machine Learning Internship at **Cognifyz IT Solutions Pvt. Ltd.** (May 2026 - June 2026).

This repository contains professional, end-to-end machine learning projects based on a comprehensive restaurant dataset. The goal of this internship was to perform exploratory data analysis, build predictive models, and develop interactive AI systems.

## 🏆 Selected Tasks

Out of the available assignments, I have completed the following three tasks, each encapsulated in its own directory with detailed documentation, **screenshots**, and **conclusion sections** outlining business insights.

1. **[Task 1: Predict Restaurant Ratings](./Task1_Predict_Restaurant_Ratings/)**
   - **Type**: Regression
   - **Highlights**: Extensive data preprocessing, categorical encoding, and training of various models including Linear Regression, Decision Trees, Random Forest, and XGBoost. Includes a detailed feature importance analysis and model performance charts.

2. **[Task 2: Restaurant Recommendation System](./Task2_Restaurant_Recommendation/)**
   - **Type**: Content-Based Filtering / Recommender System
   - **Highlights**: Utilized TF-IDF vectorization and Cosine Similarity to recommend restaurants based on user preferences. 
   - ⭐ **Bonus**: Includes an interactive **Streamlit Web Application** for a seamless user experience. Check the task folder for deployment links and screenshots!

3. **[Task 4: Location-based Analysis](./Task4_Location_Analysis/)**
   - **Type**: Geospatial Analysis
   - **Highlights**: Used `Folium` to plot interactive geographical distribution maps of thousands of restaurants and `Plotly` to extract deep insights comparing city concentration with pricing and ratings.

## 📂 Project Structure

```text
Cognifyz-Internship/
├── data/
│   └── dataset.csv                      # The core restaurant dataset
├── Task1_Predict_Restaurant_Ratings/
│   ├── Task1_Notebook.ipynb             # EDA and Regression Modeling
│   ├── feature_importance.png           # Feature Analysis Graph
│   ├── model_performance.png            # Model Performance Graph
│   └── README.md                        # Task-specific documentation & Tables
├── Task2_Restaurant_Recommendation/
│   ├── app.py                           # Interactive Streamlit Web App
│   ├── Task2_Notebook.ipynb             # Recommendation System Logic
│   ├── streamlit_app.png                # Screenshot of the Web UI
│   └── README.md                        # Task-specific documentation & Demo
├── Task4_Location_Analysis/
│   ├── Task4_Notebook.ipynb             # Interactive Maps and Plotly Visuals
│   ├── folium_map.png                   # Screenshot of the Map
│   └── README.md                        # Task-specific documentation
├── requirements.txt                     # Dependencies for the entire repository
└── README.md                            # You are here!
```

## 🛠️ Tech Stack & Libraries
All dependencies have been strictly validated. You will need the following core libraries:
- **Language**: Python 3.x
- **Data Manipulation**: `pandas`, `numpy`
- **Machine Learning**: `scikit-learn`, `xgboost`
- **Data Visualization**: `matplotlib`, `seaborn`, `plotly`, `folium`
- **Web App UI**: `streamlit`

## 🚀 How to Run Locally

1. **Clone the repository**:
   ```bash
   git clone https://github.com/pavankarthikeyaatchyuta-lab/Cognifyz-Internship
   cd Cognifyz-Internship
   ```

2. **Install Dependencies**:
   It is highly recommended to use a virtual environment. Ensure all packages from `requirements.txt` are installed.
   ```bash
   pip install -r requirements.txt
   ```

3. **Explore the Notebooks**:
   Launch Jupyter Notebook or open the `.ipynb` files in VS Code. All models are pre-trained and outputs are saved!
   ```bash
   jupyter notebook
   ```

4. **Run the Recommendation App**:
   Navigate to the Task 2 folder and start the Streamlit server:
   ```bash
   cd Task2_Restaurant_Recommendation
   streamlit run app.py
   ```

## 📜 Acknowledgements
I would like to thank **Cognifyz IT Solutions Pvt. Ltd.** for this incredible opportunity to apply my machine learning skills to real-world data and produce impactful, production-level insights.

---
*If you like this repository, feel free to star ⭐ it! Connect with me on [LinkedIn](#) to see my internship progress video.*
