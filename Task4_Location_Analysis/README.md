# Task 4: Location-based Analysis

## Objective
Perform a geographical and location-based analysis of the restaurants in the dataset to extract spatial insights.

## Workflow
1. **Data Cleaning**: Removed entries with missing or erroneous latitude/longitude coordinates (0.0, 0.0) which could skew the map.
2. **Interactive Map (Folium)**: Created an interactive map using `Folium` and `MarkerCluster`. This handles thousands of points gracefully, allowing the user to zoom into specific neighborhoods and click on restaurant markers to see their rating and cost.
3. **City-level Grouping**: Grouped data by city to find the highest concentrations of restaurants.
4. **Statistical Insights**: Calculated the average rating, cost, and price range per city. 
5. **Plotly Visualization**: Created a multi-dimensional bubble chart in `Plotly` to examine the relationship between a city's total number of restaurants, its average rating, and its average cost.

## Geospatial Visualization
To analyze the distribution of restaurants across the globe (with a heavy density in India), an interactive map was rendered using the Folium library.

### Folium Map Screenshot
![Interactive Folium Map](folium_map.png)

## How to Run
1. Ensure the dataset `dataset.csv` is inside the `../data/` directory.
2. Install the required packages via `pip install -r ../requirements.txt` (Ensuring `folium` and `plotly` are installed).
3. Open `Task4_Notebook.ipynb` using Jupyter or VS Code.
4. Run all cells sequentially.
5. An interactive map will be saved as `restaurant_distribution.html` in this directory, which you can open in any web browser!

## Results
- **Geospatial analysis identified restaurant hotspots**, showing dense clustering in major metropolitan areas (particularly New Delhi, Gurgaon, and Noida). 
- Plotly visualization revealed that cities with the highest number of restaurants do not necessarily maintain the highest average rating. 

## Business Insights
Some mid-sized cities (in terms of restaurant count) have a higher standard of ratings. This indicates potential market saturation in mega-cities, meaning new restaurants might find better success and easier high ratings in mid-sized, developing cities.

## Future Improvements
- Use spatial clustering algorithms like DBSCAN to algorithmically identify specific "food streets" or hyper-dense culinary zones.
- Incorporate temporal data to see how restaurant locations trend over time.
- Overlay external demographic or economic data onto the map to find correlations between wealth and restaurant density.
