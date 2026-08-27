# 🛍️ Customer Segmentation Web Application

An end-to-end **Unsupervised Machine Learning** web application built using **K-Means Clustering**, **Scikit-learn**, and **Streamlit**.

The application segments mall customers into distinct customer personas based on their **Annual Income** and **Spending Score**, helping businesses understand customer behavior and develop targeted marketing strategies.

## 🔗 Live Demo & Links

- 🌐 **Live Web App:** [Customer Segmentation App](https://customer-segmentation-4h44flrrpu2nhz2rhakfne.streamlit.app/)
- 📂 **GitHub Repository:** [Customer-Segmentation](https://github.com/mudassirkhan1249/Customer-Segmentation)

---

## 📌 Project Overview

Customer Segmentation enables businesses to better understand their customers and optimize marketing campaigns, customer engagement, and revenue generation.

In this project:

- Applied **StandardScaler** to normalize numerical features.
- Used the **Elbow Method (WCSS)** to determine the optimal number of clusters.
- Selected **K = 5** as the optimal number of clusters.
- Evaluated clustering quality using the **Silhouette Score**.
- Achieved a **Silhouette Score of 0.5547**, indicating reasonably strong and well-separated clusters.
- Serialized the trained model and scaler using **Joblib**.
- Built an interactive **Streamlit web application**.
- Deployed the application on **Streamlit Cloud**.

---

## 📊 Customer Personas Identified

| Cluster ID | Persona Name | Income & Spending Characteristics | Business Strategy |
|:----------:|:-------------|:----------------------------------|:------------------|
| **0** | **Standard Spenders** | Moderate Income, Moderate Spending | Retain with standard loyalty programs |
| **1** | **VIP / Target Customers 🌟** | High Income, High Spending | Main revenue drivers; target with luxury offers |
| **2** | **Careless Spenders ⚠️** | Low Income, High Spending | Responsive to impulse deals and flash sales |
| **3** | **Careful / Savers 💰** | High Income, Low Spending | Target with value packs and premium discount deals |
| **4** | **Sensible / Frugal 🛡️** | Low Income, Low Spending | Budget-conscious group; focus on essential utility offers |

---

## 🧠 Machine Learning Workflow

The project follows a complete unsupervised machine learning workflow:

```text
Raw Customer Data
       ↓
Data Preprocessing
       ↓
Feature Selection
       ↓
StandardScaler
       ↓
Elbow Method
       ↓
Select K = 5
       ↓
K-Means Clustering
       ↓
Silhouette Score Evaluation
       ↓
Customer Persona Identification
       ↓
Model Serialization
       ↓
Streamlit Web Application
       ↓
Streamlit Cloud Deployment
```

---

## 📈 Clustering Methodology

### 1. Feature Selection

The clustering model uses:

- **Annual Income**
- **Spending Score**

These features help identify groups of customers with similar purchasing behavior.

### 2. Feature Scaling

Since the numerical features can have different ranges, **StandardScaler** was used before applying K-Means clustering.

```python
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
```

### 3. Elbow Method

The **Elbow Method** was used to determine the optimal number of clusters by analyzing the Within-Cluster Sum of Squares (WCSS).

The analysis indicated that:

```text
Optimal K = 5
```

### 4. K-Means Clustering

The final clustering model was trained using **K-Means** with five clusters.

```python
from sklearn.cluster import KMeans

kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
kmeans.fit(X_scaled)
```

### 5. Model Evaluation

The clustering performance was evaluated using the **Silhouette Score**.

```text
Silhouette Score = 0.5547
```

A score of **0.5547** indicates that the resulting clusters have a reasonably good separation and cohesion.

---

## 📁 Repository Structure

```text
Customer-Segmentation/
│
├── Data/
│   └── Mall_Customers.csv
│
├── Model/
│   ├── kmeans_model.pkl
│   └── scaler.pkl
│
├── app.py
├── requirements.txt
└── README.md
```

---

## 🛠️ Tech Stack & Libraries

### Programming Language
- Python

### Data Analysis & Visualization
- Pandas
- NumPy
- Matplotlib
- Seaborn

### Machine Learning
- Scikit-learn
  - KMeans
  - StandardScaler
  - Silhouette Score

### Model Serialization
- Joblib

### Web Application
- Streamlit

### Deployment
- Streamlit Cloud

---

## ⚙️ Local Setup & Installation

### 1. Clone the Repository

```bash
git clone https://github.com/mudassirkhan1249/Customer-Segmentation.git
```

### 2. Navigate to the Project Directory

```bash
cd Customer-Segmentation
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

---

## 🌐 Deployment

The application is deployed using **Streamlit Cloud**.

You can access the live application here:

👉 [Launch Customer Segmentation App](https://customer-segmentation-4h44flrrpu2nhz2rhakfne.streamlit.app/)

---

## 🎯 Business Applications

Customer segmentation can help businesses:

- 🎯 Create targeted marketing campaigns
- 💰 Identify high-value customers
- 🛍️ Design personalized offers
- 📈 Improve customer retention
- 🔥 Identify customers likely to respond to promotions
- 💡 Develop different strategies for different customer groups

---

## 🚀 Future Improvements

Potential improvements for the project include:

- Adding more customer features such as age and gender.
- Implementing additional clustering algorithms such as DBSCAN and Hierarchical Clustering.
- Adding interactive cluster visualizations.
- Providing personalized marketing recommendations.
- Adding real-time customer segmentation.
- Comparing multiple clustering algorithms using different evaluation metrics.

---

## 👤 Author

**Mudassir Khan**

- 🐙 GitHub: [@mudassirkhan1249](https://github.com/mudassirkhan1249)
- 📂 Project Repository: [Customer-Segmentation](https://github.com/mudassirkhan1249/Customer-Segmentation)

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub!
