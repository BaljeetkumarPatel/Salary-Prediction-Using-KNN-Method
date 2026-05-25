# Salary Prediction Using KNN Method

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)

A machine learning project that predicts salaries based on years of experience using the **K-Nearest Neighbors (KNN)** algorithm. This project includes a Flask web application with an interactive HTML interface for making real-time predictions.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Dataset](#dataset)
- [Model Performance](#model-performance)
- [Screenshots](#screenshots)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Technologies Used](#technologies-used)
- [Results & Analysis](#results--analysis)
- [Future Improvements](#future-improvements)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

This project implements a **K-Nearest Neighbors (KNN)** machine learning model to predict employee salaries based on their years of work experience. The project includes:

- **Data Analysis & Preprocessing**: Comprehensive exploratory data analysis with visualizations
- **Model Training**: KNN model optimization with hyperparameter tuning
- **Web Application**: Interactive Flask-based web interface for real-time predictions
- **API Endpoint**: RESTful API for programmatic access to predictions

---

## ✨ Features

- 📊 **Data Analysis**: Complete EDA with correlation heatmaps and statistical analysis
- 🤖 **ML Model**: Optimized KNN model trained on salary data
- 🌐 **Web Interface**: User-friendly HTML/CSS interface for predictions
- 🔌 **REST API**: JSON-based API endpoint for integration
- 💾 **Serialized Model**: Pre-trained model saved as pickle file for quick deployment
- 📈 **Performance Metrics**: Detailed model evaluation and accuracy analysis

---

## 📁 Project Structure

```
Salary-Prediction-Using-KNN-Method/
├── README.md                      # Project documentation
├── app.py                         # Flask application
├── index.html                     # Web interface
├── work Que.ipynb                 # Jupyter notebook with analysis & training
├── Salary_dataset.csv             # Dataset file
├── best_salary_model.pkl          # Trained KNN model
├── .gitignore                     # Git ignore file
└── Screenshot/                    # Project screenshots
    ├── Hero Section.png
    ├── About Model.png
    ├── Heatmap.png
    └── Output.png
```

---

## 📊 Dataset

**File**: `Salary_dataset.csv`

The dataset contains:
- **Experience (Years)**: Years of work experience (independent variable)
- **Salary**: Annual salary in USD (dependent variable)

### Data Characteristics:
- Number of samples: Available in the CSV file
- Features: 1 (Years of Experience)
- Target: Salary (continuous variable)
- Data type: Numeric

---

## 🎓 Model Performance

### Algorithm: K-Nearest Neighbors (KNN)

The KNN model was trained with the following specifications:

- **Optimal K value**: Determined through hyperparameter tuning
- **Distance metric**: Euclidean distance
- **Train-Test Split**: 80-20 split
- **Scaling**: StandardScaler normalization applied

### Performance Metrics:
- **Mean Absolute Error (MAE)**: Calculated during model evaluation
- **R² Score**: Model coefficient of determination
- **Root Mean Squared Error (RMSE)**: Prediction error measure

*Detailed metrics available in the Jupyter notebook*

---

## 📸 Screenshots

### 1. Hero Section
The main landing page with project title and interactive interface.

![Hero Section](Screenshot/Hero%20Section.png)

*Figure 1: Hero Section - Main interface of the web application*

---

### 2. About Model
Detailed information about the KNN model, algorithm explanation, and parameters used.

![About Model](Screenshot/About%20Model.png)

*Figure 2: About Model - Model architecture and configuration details*

---

### 3. Heatmap Analysis
Correlation heatmap showing relationships between variables in the dataset.

![Heatmap](Screenshot/Heatmap.png)

*Figure 3: Heatmap - Feature correlation analysis from exploratory data analysis*

---

### 4. Output/Prediction Results
Example output showing predicted salary based on user input (years of experience).

![Output](Screenshot/Output.png)

*Figure 4: Output - Prediction results displayed in the web interface*

---

## 🚀 Installation & Setup

### Prerequisites:
- Python 3.7 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone the Repository

```bash
git clone https://github.com/BaljeetkumarPatel/Salary-Prediction-Using-KNN-Method.git
cd Salary-Prediction-Using-KNN-Method
```

### Step 2: Create Virtual Environment

```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Or install individual packages:

```bash
pip install flask numpy scikit-learn joblib pandas jupyter notebook matplotlib seaborn
```

### Step 4: Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

---

## 💻 Usage

### Using the Web Interface:

1. Open your browser and navigate to `http://localhost:5000`
2. Enter the **years of experience** in the input field
3. Click the **"Predict Salary"** button
4. View the predicted salary in the results section

### Using the REST API:

**Endpoint**: `POST /predict`

**Request Format**:
```bash
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"experience": 5}'
```

**Response Format**:
```json
{
  "predicted_salary": 45000.00
}
```

---

## 🔌 API Documentation

### Predict Endpoint

**URL**: `/predict`

**Method**: `POST`

**Request Headers**:
```
Content-Type: application/json
```

**Request Body**:
```json
{
  "experience": <float>
}
```

**Parameters**:
- `experience` (required): Years of experience as a float or integer

**Success Response (200 OK)**:
```json
{
  "predicted_salary": <float>
}
```

**Error Response (400 Bad Request)**:
```json
{
  "error": "Missing 'experience' in request body."
}
```

or

```json
{
  "error": "Experience must be a valid number."
}
```

**Example Request**:
```bash
# Predict salary for 3 years of experience
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"experience": 3}'
```

**Example Response**:
```json
{
  "predicted_salary": 35000.50
}
```

---

## 🛠️ Technologies Used

| Technology | Purpose |
|-----------|---------|
| **Python** | Programming language |
| **Scikit-Learn** | Machine learning library (KNN model) |
| **Flask** | Web framework for API & web server |
| **Pandas** | Data manipulation & analysis |
| **NumPy** | Numerical computing |
| **Matplotlib** | Data visualization |
| **Seaborn** | Statistical data visualization |
| **Joblib** | Model serialization |
| **HTML/CSS/JavaScript** | Web interface frontend |
| **Jupyter Notebook** | Interactive development & analysis |

---

## 📈 Results & Analysis

### Key Findings:

1. **Linear Relationship**: There is a strong positive correlation between years of experience and salary
2. **Model Accuracy**: KNN model demonstrates reliable predictions within reasonable error margins
3. **Scalability**: The model can handle various input ranges effectively

### Analysis Details:

Comprehensive analysis including:
- Correlation analysis between features
- Distribution analysis of salary data
- Model training and validation results
- Cross-validation scores
- Performance comparison with other models (if applicable)

*For detailed analysis, refer to `work Que.ipynb`*

---

## 🔮 Future Improvements

- [ ] Add more features (education level, job title, location, etc.)
- [ ] Implement additional ML algorithms (Linear Regression, Polynomial Regression, etc.)
- [ ] Add model comparison visualization
- [ ] Implement model retraining pipeline
- [ ] Add database integration for historical predictions
- [ ] Deploy to cloud platform (Heroku, AWS, Google Cloud)
- [ ] Create mobile application
- [ ] Add data validation and anomaly detection
- [ ] Implement authentication for API access
- [ ] Add prediction confidence intervals

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

**Steps to contribute**:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 📧 Contact & Support

**Author**: Baljeet Kumar Patel

**Repository**: [BaljeetkumarPatel/Salary-Prediction-Using-KNN-Method](https://github.com/BaljeetkumarPatel/Salary-Prediction-Using-KNN-Method)

For issues, questions, or suggestions, please open an [GitHub Issue](https://github.com/BaljeetkumarPatel/Salary-Prediction-Using-KNN-Method/issues).

---

## 🙌 Acknowledgments

- Dataset source: [Specify if applicable]
- Inspired by machine learning best practices
- Special thanks to the open-source community

---

**Last Updated**: May 25, 2026

**Status**: ✅ Active & Maintained
