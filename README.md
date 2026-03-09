# AI-Based Warehouse Optimization Dashboard

An intelligent warehouse optimization system that predicts warehouse load using Machine Learning and provides a real-time dashboard for analysis.

This project demonstrates how Artificial Intelligence can be used to improve warehouse operations by predicting **Load Processing Numbers (LPN)** based on operational parameters.

---

## Features

- AI-based prediction using Random Forest Regression
- Interactive dashboard using Streamlit
- Real-time prediction interface
- Prediction history stored in SQLite database
- Data visualization with charts
- Downloadable prediction reports

---

## Machine Learning Model

The system uses a **Random Forest Regressor** trained on warehouse operational data.

### Input Features
- Total Load Processed (TLP)
- Total Operational Hours (TOH)
- Staffing Level

### Output
- Predicted Load Processing Number (LPN)

---

## 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- SQLite
- Matplotlib

---

## Dashboard Preview

The dashboard allows users to:

1. Enter warehouse operational data
2. Run AI prediction
3. View prediction results instantly
4. Analyze previous predictions
5. Visualize trends using graphs

---

## ⚙ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/AI-based-Warehouse-Optimization.git

 Navigate to the project folder:

cd AI-based-Warehouse-Optimization

Install required libraries:

pip install -r requirements.txt

Run the application:

streamlit run app.py

## Project Structure
AI-based-Warehouse-Optimization
│
├── app.py
├── requirements.txt
├── warehouse.db
└── README.md
##Future Improvements

Add advanced ML models for higher accuracy
Integrate real warehouse datasets
Deploy using cloud platforms
Add predictive analytics dashboard

#License
This project is developed for educational and research purposes.
