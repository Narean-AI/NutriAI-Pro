import streamlit as st
import pandas as pd
import random

st.set_page_config(
    page_title="NutriAI Pro",
    page_icon="🥗",
    layout="wide"
)

# ---------------- CSS ---------------- #

st.markdown("""
<style>

.stApp {
    background: linear-gradient(to right, #0f172a, #111827);
    color: white;
}

.title {
    font-size: 60px;
    font-weight: 800;
    color: #4ade80;
}

.subtitle {
    color: #94a3b8;
    font-size: 22px;
}

.card {
    background: #1e293b;
    padding: 25px;
    border-radius: 18px;
    margin-bottom: 20px;
    box-shadow: 0px 0px 12px rgba(0,0,0,0.3);
}

.meal-card {
    background: #111827;
    padding: 20px;
    border-radius: 16px;
    border-left: 5px solid #4ade80;
    margin-bottom: 15px;
}

.big {
    font-size: 30px;
    font-weight: bold;
}

.small {
    color: #94a3b8;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #

st.markdown('<p class="title">🥗 NutriAI Pro</p>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">AI-Powered Smart Nutrition & Body Optimization Platform</p>',
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ---------------- #

st.sidebar.title("⚙️ Personal Details")

name = st.sidebar.text_input("Your Name", "Narean")

age = st.sidebar.slider("Age", 15, 60, 20)

gender = st.sidebar.selectbox(
    "Gender",
    ["Male", "Female"]
)

weight = st.sidebar.slider("Weight (kg)", 35, 150, 60)

height = st.sidebar.slider("Height (cm)", 140, 220, 170)

goal = st.sidebar.selectbox(
    "Goal",
    ["Fat Loss", "Muscle Gain", "Maintenance"]
)

activity = st.sidebar.selectbox(
    "Activity Level",
    ["Sedentary", "Moderate", "Active"]
)

diet = st.sidebar.selectbox(
    "Diet Type",
    ["Vegetarian", "Non-Vegetarian"]
)

# ---------------- CALCULATIONS ---------------- #

height_m = height / 100

bmi = weight / (height_m ** 2)

# BMR
if gender == "Male":
    bmr = 10 * weight + 6.25 * height - 5 * age + 5
else:
    bmr = 10 * weight + 6.25 * height - 5 * age - 161

activity_multiplier = {
    "Sedentary": 1.2,
    "Moderate": 1.55,
    "Active": 1.8
}

tdee = bmr * activity_multiplier[activity]

if goal == "Fat Loss":
    calories = tdee - 400
elif goal == "Muscle Gain":
    calories = tdee + 350
else:
    calories = tdee

protein = weight * 2
carbs = calories * 0.45 / 4
fats = calories * 0.25 / 9
fiber = 30
water = weight * 0.035

# ---------------- METRICS ---------------- #

st.subheader("📊 Body Analytics Dashboard")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("🔥 Calories", f"{int(calories)}")
c2.metric("💪 Protein", f"{int(protein)}g")
c3.metric("🍚 Carbs", f"{int(carbs)}g")
c4.metric("🥑 Fats", f"{int(fats)}g")
c5.metric("💧 Water", f"{water:.1f}L")

# ---------------- BODY STATUS ---------------- #

st.subheader("🧠 AI Health Assessment")

if bmi < 18.5:
    st.warning("⚠️ Underweight — Increase calorie intake & strength training.")
elif bmi < 25:
    st.success("✅ Healthy body composition.")
else:
    st.error("🚨 Overweight — Focus on calorie deficit & cardio.")

st.info(f"""
### 📌 Your BMI: {bmi:.1f}

### 🧬 Basal Metabolic Rate:
{int(bmr)} kcal/day

### ⚡ Estimated Daily Energy Expenditure:
{int(tdee)} kcal/day
""")

# ---------------- MACRO CHART ---------------- #

st.subheader("📈 Macronutrient Breakdown")

macro_df = pd.DataFrame({
    "Macros": ["Protein", "Carbs", "Fats"],
    "Amount": [protein, carbs, fats]
})

st.bar_chart(macro_df.set_index("Macros"))

# ---------------- MEAL DATABASE ---------------- #

veg_breakfast = [
    ("Oats + Banana + Peanut Butter", 450),
    ("Idli + Sambar + Coconut Chutney", 400),
    ("Paneer Sandwich + Milk", 520),
    ("Poha + Boiled Eggs", 430)
]

veg_lunch = [
    ("Brown Rice + Dal + Paneer Curry", 700),
    ("Chapati + Rajma + Salad", 650),
    ("Veg Biryani + Curd", 750),
    ("Quinoa Bowl + Tofu", 680)
]

veg_dinner = [
    ("Chapati + Mixed Veg Curry", 500),
    ("Paneer Salad Bowl", 450),
    ("Soup + Grilled Tofu", 420),
    ("Khichdi + Curd", 480)
]

nonveg_breakfast = [
    ("Egg Omelette + Toast + Milk", 500),
    ("Chicken Sandwich + Banana", 550),
    ("Boiled Eggs + Oats", 480),
    ("Protein Smoothie Bowl", 520)
]

nonveg_lunch = [
    ("Chicken Breast + Rice + Salad", 780),
    ("Fish Curry + Brown Rice", 720),
    ("Grilled Chicken Wrap", 690),
    ("Egg Fried Rice + Veggies", 750)
]

nonveg_dinner = [
    ("Grilled Fish + Veggies", 550),
    ("Chicken Soup + Chapati", 520),
    ("Omelette + Salad Bowl", 450),
    ("Chicken Stir Fry", 580)
]

# ---------------- MEAL PLAN ---------------- #

st.subheader("🍽 AI Personalized Meal Plan")

if diet == "Vegetarian":
    breakfast = random.choice(veg_breakfast)
    lunch = random.choice(veg_lunch)
    dinner = random.choice(veg_dinner)
else:
    breakfast = random.choice(nonveg_breakfast)
    lunch = random.choice(nonveg_lunch)
    dinner = random.choice(nonveg_dinner)

snack_calories = int(calories * 0.15)

meals = [
    ("🌅 Breakfast", breakfast),
    ("☀️ Lunch", lunch),
    ("🌙 Dinner", dinner),
    ("🥜 Healthy Snacks", (f"Nuts + Fruits + Greek Yogurt", snack_calories))
]

for meal_name, meal in meals:

    st.markdown(f"""
    <div class="meal-card">
        <div class="big">{meal_name}</div>
        <br>
        <div style='font-size:22px'>{meal[0]}</div>
        <br>
        <div class="small">Estimated Calories: {meal[1]} kcal</div>
    </div>
    """, unsafe_allow_html=True)

# ---------------- MICRONUTRIENTS ---------------- #

st.subheader("🧪 Micronutrient Targets")

micro_df = pd.DataFrame({
    "Nutrient": ["Fiber", "Calcium", "Iron", "Vitamin C"],
    "Target": ["30g", "1000mg", "18mg", "90mg"]
})

st.table(micro_df)

# ---------------- WORKOUT PLAN ---------------- #

st.subheader("🏋️ AI Workout Recommendation")

workout_map = {
    "Fat Loss": [
        "30 mins Running",
        "HIIT Circuit",
        "Cycling",
        "Core Training"
    ],
    "Muscle Gain": [
        "Push Pull Legs Split",
        "Progressive Overload",
        "Heavy Compound Lifts",
        "Protein Recovery"
    ],
    "Maintenance": [
        "Walking",
        "Mobility Work",
        "Light Strength Training",
        "Sports Activity"
    ]
}

for workout in workout_map[goal]:
    st.success(workout)

# ---------------- WEEKLY INSIGHTS ---------------- #

st.subheader("📅 Weekly AI Insights")

insights = [
    "You are likely to improve body composition in 6-8 weeks.",
    "Protein intake is optimal for your goal.",
    "Sleep quality strongly affects recovery.",
    "Hydration level should be increased slightly.",
    "Strength training frequency can improve results."
]

for insight in insights:
    st.info(insight)

# ---------------- PROGRESS ---------------- #

st.subheader("🚀 Daily Goal Completion")

progress = random.randint(55, 95)

st.progress(progress)

st.write(f"{name}, your daily health adherence score is {progress}%")

# ---------------- FOOTER ---------------- #

st.markdown("---")

