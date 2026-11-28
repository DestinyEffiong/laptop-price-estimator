# Used Laptop Price Estimator

Estimates a laptop's price in euros from its specs, using a Random Forest model.

## Dataset
Kaggle "Laptop Price" by Muhammet Varli (1303 laptops).

## Results on test data
| Model | MAE | RMSE | R2 |
|---|---|---|---|
| Linear Regression | 235.4 | 337.0 | 0.776 |
| Random Forest | 187.8 | 309.1 | 0.812 |
| Tuned KNN | 201.7 | 302.6 | 0.820 |

Random Forest was chosen for its lowest cross-validation MAE (181.9).

## Limitations
- The data has general laptop prices, not strictly used laptop prices.
- Only the first drive is counted for laptops with two drives.
- Errors are larger on average for expensive laptops.

## Run locally
    pip install -r requirements.txt
    streamlit run app.py