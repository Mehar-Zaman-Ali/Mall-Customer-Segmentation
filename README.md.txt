# Mall Customer Segmentation

This project performs customer segmentation using K-Means Clustering on mall customer data. It identifies distinct customer groups based on annual income and spending score to assist in targeted marketing strategies.

## 📊 Objective

To analyze customer behavior and segment them into clusters based on:
- **Annual Income**
- **Spending Score**

## 🧠 Techniques Used

- K-Means Clustering
- Elbow Method to determine optimal K
- Data Scaling using MinMaxScaler
- KDE plots and visualizations (Seaborn, Matplotlib)

## 📁 Dataset

The dataset used is `Mall Customers.xlsx`, which contains fields like:
- `CustomerID`
- `Gender`
- `Age`
- `Annual Income (k$)`
- `Spending Score (1-100)`
- `Marital Status`

## 🔧 How to Run

1. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
