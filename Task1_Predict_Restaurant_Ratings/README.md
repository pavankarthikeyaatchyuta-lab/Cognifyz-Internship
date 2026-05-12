# Task 1: Predict Restaurant Ratings

## Objective
Build a machine learning model to predict the aggregate rating of a restaurant based on various features such as cost, location, and services offered.

## Workflow
1. **Data Preprocessing**: Handled missing values in the `Cuisines` column. Dropped irrelevant identifiers. Encoded binary and categorical columns using Label Encoding.
2. **Feature Engineering & Scaling**: Used `StandardScaler` to scale numerical features like `Average Cost for two` and `Votes`.
3. **Model Training**: Trained four different models to compare baseline and advanced ensemble techniques.

## Model Performance
The performance of the models was evaluated using Mean Squared Error (MSE) and R-squared ($R^2$) Score. The ensemble methods performed exceptionally well compared to the baseline linear regression.

| Model | R² Score | RMSE |
| :--- | :--- | :--- |
| Linear Regression | 0.303 | 1.259 |
| Decision Tree | 0.924 | 0.414 |
| Random Forest | 0.961 | 0.297 |
| XGBoost | **0.962** | **0.295** |

### Model Comparison Graph
![Model Performance Graph](model_performance.png)

## Feature Importance
To make the model interpretable, the feature importance was extracted from the Random Forest model. 

### Top Features Driving Restaurant Ratings
![Feature Importance](feature_importance.png)

As seen in the graph, the total number of **Votes** is by far the strongest predictor of a high restaurant rating.

## How to Run
1. Ensure the dataset `dataset.csv` is inside the `../data/` directory.
2. Install the required packages via `pip install -r ../requirements.txt` (This includes `xgboost`, `pandas`, `scikit-learn`, etc.).
3. Open `Task1_Notebook.ipynb` using Jupyter or VS Code.
4. Run all cells sequentially.

## Results
- **XGBoost achieved the highest $R^2$ score** (96.2%) and lowest error, making it the ideal production model for this dataset.
- Popularity (total number of votes) directly correlates with the final rating, proving to be the most dominant predictor.
- Customers heavily factor in the price they are paying (`Average Cost for two`) when deciding what rating to leave.

## Business Insights
Restaurants looking to improve their rating should focus heavily on customer engagement (driving more votes/reviews) and ensure their pricing is accurately represented.

## Future Improvements
- Implement GridSearch or RandomSearch for hyperparameter tuning on the XGBoost model.
- Experiment with Deep Learning models (like Neural Networks) for predicting continuous ratings.
- Deploy the model as a real-time REST API using FastAPI.
