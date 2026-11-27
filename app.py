import streamlit as st

st.set_page_config(
    page_title="Unit Converter | محول الوحدات",
    page_icon="🌿",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #f3faf2 0%, #ffffff 100%);
}
h1, h2, h3 {
    color: #286b35;
}
div.stButton > button {
    background: #4caf50;
    color: white;
    border: 0;
    border-radius: 12px;
    min-height: 45px;
    font-weight: 700;
}
div.stButton > button:hover {
    background: #388e3c;
    color: white;
    border: 0;
}
div[data-testid="stMetric"] {
    background: #e0f2df;
    padding: 18px;
    border-radius: 15px;
}
div[data-testid="stSelectbox"] label,
div[data-testid="stNumberInput"] label {
    color: #286b35;
    font-weight: 600;
}
.project-footer {
    text-align: center;
    color: #286b35;
    line-height: 1.9;
    padding: 12px;
}
</style>
""", unsafe_allow_html=True)

language = st.selectbox("Language / اللغة", ["English", "العربية"])
is_ar = language == "العربية"

if is_ar:
    title = "محول الوحدات"
    subtitle = "حوّل وحداتك بسهولة وسرعة!"
    category_label = "اختر نوع التحويل"
    value_label = "أدخل القيمة"
    from_label = "من"
    to_label = "إلى"
    convert_label = "حوّل الآن"
    result_label = "النتيجة"
    invalid_label = "يرجى اختيار وحدتين مختلفتين."
    categories = {
        "📏 الطول": "Length",
        "⚖️ الوزن": "Weight",
        "🌡️ درجة الحرارة": "Temperature",
        "📐 المساحة": "Area",
        "🧪 الحجم": "Volume",
        "🚗 السرعة": "Speed",
    }
else:
    title = "UNIT CONVERTER"
    subtitle = "Convert your units easily and quickly!"
    category_label = "Choose a conversion category"
    value_label = "Enter a value"
    from_label = "From"
    to_label = "To"
    convert_label = "Convert now"
    result_label = "Result"
    invalid_label = "Please choose two different units."
    categories = {
        "📏 Length": "Length",
        "⚖️ Weight": "Weight",
        "🌡️ Temperature": "Temperature",
        "📐 Area": "Area",
        "🧪 Volume": "Volume",
        "🚗 Speed": "Speed",
    }

st.markdown(
    f"<h1 style='text-align:center;'>🌿 {title}</h1>",
    unsafe_allow_html=True
)
st.markdown(
    "<h3 style='text-align:center;color:#286B35;'>"
    "FUTURE WINDOWS INTERNATIONAL SCHOOL"
    "</h3>",
    unsafe_allow_html=True
)

st.markdown(
    f"<h1 style='text-align:center;'>🌿 {title}</h1>",
    unsafe_allow_html=True
)
st.divider()

conversion_units = {
    "Length": {
        "Meters": 1,
        "Kilometers": 1000,
        "Centimeters": 0.01,
        "Millimeters": 0.001,
        "Miles": 1609.344,
        "Feet": 0.3048,
        "Inches": 0.0254,
    },
    "Weight": {
        "Kilograms": 1,
        "Grams": 0.001,
        "Milligrams": 0.000001,
        "Pounds": 0.45359237,
        "Ounces": 0.028349523125,
    },
    "Area": {
        "Square meters": 1,
        "Square kilometers": 1_000_000,
        "Square centimeters": 0.0001,
        "Hectares": 10_000,
        "Acres": 4046.8564224,
    },
    "Volume": {
        "Liters": 1,
        "Milliliters": 0.001,
        "Cubic meters": 1000,
        "Cups (US)": 0.2365882365,
        "Gallons (US)": 3.785411784,
    },
    "Speed": {
        "Meters/second": 1,
        "Kilometers/hour": 1 / 3.6,
        "Miles/hour": 0.44704,
        "Feet/second": 0.3048,
    },
}

category_choice = st.selectbox(category_label, list(categories.keys()))
category = categories[category_choice]
value = st.number_input(value_label, value=1.0, step=1.0, format="%.6f")

if category == "Temperature":
    available_units = ["Celsius", "Fahrenheit", "Kelvin"]
else:
    available_units = list(conversion_units[category].keys())

col1, col2 = st.columns(2)
with col1:
    from_unit = st.selectbox(from_label, available_units, key="from_unit")
with col2:
    to_unit = st.selectbox(to_label, available_units, index=1 if len(available_units) > 1 else 0, key="to_unit")

if st.button(convert_label, use_container_width=True):
    if from_unit == to_unit:
        st.info(invalid_label)
    else:
        if category == "Temperature":
            if from_unit == "Celsius":
                celsius = value
            elif from_unit == "Fahrenheit":
                celsius = (value - 32) * 5 / 9
            else:
                celsius = value - 273.15

            if to_unit == "Celsius":
                result = celsius
            elif to_unit == "Fahrenheit":
                result = (celsius * 9 / 5) + 32
            else:
                result = celsius + 273.15
        else:
            base_value = value * conversion_units[category][from_unit]
            result = base_value / conversion_units[category][to_unit]

        st.success(result_label)
        st.metric(label=to_unit, value=f"{result:,.6f}".rstrip("0").rstrip("."))

st.divider()

if is_ar:
    footer = """
    <div class="project-footer">
        <b>إعداد: Osama Ahmad</b><br>
        بإشراف الأستاذ: Ziad Al-Khouli
    </div>
    """
else:
    footer = """
    <div class="project-footer">
        <b>Prepared by: Osama Ahmad</b><br>
        Supervised by: Mr. Ziad Al-Khouli
    </div>
    """
st.markdown(footer, unsafe_allow_html=True)
