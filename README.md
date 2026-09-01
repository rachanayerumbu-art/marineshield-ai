# 🌊 MarineShield AI

### Intelligent Maritime Risk Prediction and Community Rescue Network

MarineShield AI is an **AI-powered maritime safety system** designed to predict marine risk conditions using weather parameters and provide safety information for people operating in coastal and fishing areas.

The system uses a **Random Forest Machine Learning model** to classify conditions as **SAFE** or **DANGER** based on temperature, wind speed, humidity, and atmospheric pressure.

## 🚨 Key Features

### 🤖 AI Risk Prediction

Uses a trained Random Forest classification model to analyze:

* Temperature
* Wind speed
* Humidity
* Atmospheric pressure

The system produces a maritime risk status:

* 🟢 **SAFE**
* 🔴 **DANGER**

### 🌦️ Weather Data

MarineShield AI retrieves weather information using **wttr.in**, which does not require an API key.

If live weather data cannot be retrieved, the system uses predefined demonstration weather data for selected locations.

Supported demonstration locations include:

* Mangalore / Mangaluru
* Udupi
* Karwar
* Goa
* Mumbai
* Kochi

### 🗺️ Safe Route Recommendation

Based on the AI prediction, the system provides a recommended route.

For safe conditions:

```text
Harbor → Point 1 → Fishing Zone
```

For dangerous conditions:

```text
Harbor → Point 2 → Nearshore Fishing Area
```

### 🚤 Community Rescue Network

The dashboard displays nearby community rescue boats, including example locations such as:

* Boat Alpha
* Boat Bravo
* Boat Charlie

### 🆘 SOS Emergency System

The application provides an SOS page where users can send an emergency request.

The current system returns a confirmation that nearby boats and rescue authorities have been notified.

## 🧠 Machine Learning Model

MarineShield AI uses the **Random Forest Classifier** from Scikit-learn.

### Input Features

```text
temperature
wind
humidity
pressure
```

### Output

```text
0 → SAFE
1 → DANGER
```

The trained model is saved as:

```text
model/risk_model.pkl
```

## 🛠️ Technologies Used

* **Python**
* **Flask**
* **HTML**
* **CSS**
* **JavaScript**
* **Scikit-learn**
* **Random Forest Classifier**
* **Pandas**
* **Joblib**
* **Requests**
* **wttr.in Weather Service**


> Make sure the actual filenames and folders in your GitHub repository match this structure.

## ⚙️ How the System Works

```text
User enters coastal location
          ↓
      Flask Server
          ↓
     Weather Data
          ↓
 Temperature / Wind / Humidity / Pressure
          ↓
   Random Forest Model
          ↓
     Risk Prediction
       ↙       ↘
    SAFE       DANGER
      ↓          ↓
 Safe Route   Nearshore Route
      ↓          ↓
        Dashboard
```

## 🔧 Installation

### 1. Clone the Repository

```bash
git clone <your-github-repository-link>
```

### 2. Open the Project

```bash
cd MarineShieldAI
```

### 3. Install Required Libraries

```bash
pip install flask requests pandas scikit-learn joblib
```

### 4. Train the Model

Run:

```bash
python train_model.py
```

This trains the Random Forest model using `marine_data.csv` and creates:

```text
model/risk_model.pkl
```

### 5. Start the Flask Application

```bash
python app.py
```

The application will run locally at:

```text
http://127.0.0.1:5000
```

## 📊 Model Training

The model is trained using data from:

```text
marine_data.csv
```

The training process selects four features:

```python
temperature
wind
humidity
pressure
```

and uses the `risk` column as the target variable.

A Random Forest Classifier with **100 decision trees** is used for training.

## 🧪 Risk Prediction

The project also includes a prediction function that accepts:

```text
Temperature
Wind
Humidity
Pressure
```

and returns:

```text
Status
Safety Score
```


## 🆘 SOS Function

The application includes an SOS endpoint:

```text
/sendSOS
```

When triggered, it returns an emergency confirmation message indicating that nearby boats and rescue authorities have been notified.

> In the current implementation, this is a demonstration feature; the code does not actually contact real rescue authorities or boats.

## 🎯 Project Objective

The objective of MarineShield AI is to demonstrate how **Artificial Intelligence, weather information, route recommendations, and community rescue support** can be combined into a maritime safety platform.

The project focuses on providing an accessible interface for identifying potentially dangerous marine conditions and supporting emergency response.



*Using Artificial Intelligence to support safer maritime environments.*
