# 🚀 SpaceX Falcon 9: Predictive Landing Analysis

**IBM Data Science Professional Capstone Project**

## 📝 Executive Summary

### The Challenge

SpaceX advertises Falcon 9 rocket launches on its website with a cost of **$62 million**; other providers cost upward of **$165 million** each. Much of the savings are because SpaceX can reuse the first stage. Therefore, if we can predict whether the first stage will land, we can determine the cost of a launch.

**The Goal:** Build a machine learning pipeline to predict the success of the first-stage landing with high accuracy.

---

### 🔍 Methodology & Workflow

The project was executed across a modular pipeline to ensure reproducibility and scalability:

1. **Data Acquisition:** Utilized **SpaceX API** and **Web Scraping** (BeautifulSoup) to gather historical launch records.
2. **Data Wrangling:** Handled missing values (imputing Payload Mass) and converted landing outcomes into binary labels (1 = Success, 0 = Failure).
3. **Exploratory Data Analysis (EDA):**
* **SQL:** Queried a SQLite database to find patterns in launch sites and payload ranges.
* **Visualization:** Used Seaborn and Matplotlib to identify that "Success Rate" improves significantly with increased "Flight Number" (learning curve).


4. **Geospatial Analysis:** Developed an interactive **Folium** map to visualize launch site proximities to railways, highways, and coastlines.
5. **Interactive Dashboard:** Built a **Plotly Dash** application allowing users to filter data by launch site and payload mass in real-time.
6. **Machine Learning:** Evaluated Logistic Regression, SVM, Decision Tree, and K-Nearest Neighbors using `GridSearchCV` for hyperparameter tuning.

---

### 📊 Key Insights & Results

| Metric | Result |
| --- | --- |
| **Best Performing Model** | Support Vector Machine (SVM) |
| **Best Accuracy Score** | **94.44%** on the test set (17 of 18 launches) |
| **Key Success Factor** | Payload Mass and Orbit Type (ES-L1/SSO had 100% success) |
| **Launch Site Impact** | KSC LC-39A shows the highest volume and consistency. |

*The test set is small (18 launches), so each prediction moves accuracy by about 5.5 points; treat the model comparison as indicative.*

---

### ⚙️ How to Run

This project is fully containerized for easy deployment.

**1. Clone the Repository:**

```bash
git clone https://github.com/joanna88/ADSCapstone.git
cd ADSCapstone

```

**2. Run with Docker:**

```bash
docker build -t spacex-app .
docker run -p 8050:8050 spacex-app

# or: docker compose up --build

```

*Access the interactive dashboard at `http://localhost:8050`.*

**Or run locally without Docker:**

```bash
pip install -r requirements.txt
python scripts/spacex_dash_app.py
```

**Explore the notebooks (JupyterLab in Docker):**

```bash
docker compose run --rm -p 8888:8888 spacex-app \
  jupyter lab --ip=0.0.0.0 --port=8888 --allow-root --no-browser
```

*Open the `http://127.0.0.1:8888/lab?token=...` link printed in the terminal.*

> Note: `01_data_collection.ipynb` pulls live data from the public SpaceX API (`api.spacexdata.com`), which is not always available. Its output is saved in `data/dataset_part_1.csv`, so the later notebooks run without it.
