# 🏃 Workout & Step Consistency Coach

An AI-powered fitness tracking application that helps users monitor their daily steps, workout activities, and weekly fitness progress. It analyzes fitness data and provides personalized, encouraging recommendations to improve workout consistency.

## 🚀 Project Overview

The Workout & Step Consistency Coach is designed to help users maintain a healthy lifestyle by tracking their fitness activities and understanding their progress over time.

Users can upload fitness data in CSV format, view interactive progress charts, calculate fitness metrics, and receive AI-powered coaching recommendations.

## ✨ Key Features

- 📊 **Fitness Dashboard** – View weekly fitness performance.
- 👟 **Step Tracking** – Monitor total and average steps.
- 💪 **Workout Tracking** – Track workout days and workout duration.
- 📈 **Progress Visualization** – Interactive charts for steps and workouts.
- 🎯 **Goal Tracking** – Set weekly step and workout goals.
- 🤖 **AI Fitness Coach** – Get personalized fitness suggestions.
- 📁 **CSV Upload** – Upload fitness records for analysis.
- 📅 **Weekly Summary** – Understand fitness consistency and progress.
- 💬 **AI Recommendations** – Receive realistic suggestions for the next week.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application frontend |
| Pandas | Fitness data processing |
| Plotly | Interactive visualizations |
| Gemini API | AI-powered fitness recommendations |
| Matplotlib | Data visualization |
| CSV | Fitness data storage |

## 📂 Project Structure

```text
Workout_Step_Consistency_Coach/
│
├── app.py
├── requirements.txt
├── README.md
├── .env
│
├── modules/
│   ├── data_processor.py
│   ├── analytics.py
│   ├── visualizations.py
│   └── ai_coach.py
│
└── data/
    └── fitness_data.csv
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Workout-Step-Consistency-Coach.git
```

### 2. Navigate to the Project Folder

```bash
cd Workout-Step-Consistency-Coach
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Gemini API Key

Create a `.env` file in the project root directory.

```env
GEMINI_API_KEY=your_api_key_here
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

**Important:** Never upload your `.env` file or expose your API key publicly.

### 7. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 📊 Sample Fitness Dataset

The application supports CSV files with the following columns:

| week | steps | workout_days | workout_minutes |
|---|---:|---:|---:|
| Week 1 | 35000 | 3 | 90 |
| Week 2 | 42000 | 4 | 120 |
| Week 3 | 38000 | 3 | 100 |
| Week 4 | 50000 | 5 | 150 |

## 🎯 Project Objectives

1. Monitor weekly fitness activities.
2. Analyze step counts and workout consistency.
3. Visualize fitness progress using charts.
4. Calculate fitness performance metrics.
5. Provide AI-based fitness recommendations.
6. Encourage users to achieve realistic fitness goals.

## 🔮 Future Enhancements

- Daily calorie tracking.
- Heart rate monitoring integration.
- Wearable device integration.
- User login and personal fitness profiles.
- Advanced AI fitness recommendations.
- Mobile-friendly fitness dashboard.

## 👨‍💻 Developer

**GOKILAMANIKANDAN P**

Computer Science and Engineering Student

**Interests:** Artificial Intelligence, Python Development, Cloud Computing and Software Development.

## 📄 License

This project is licensed under the MIT License.

---

⭐ If you find this project useful, consider giving it a star on GitHub!
