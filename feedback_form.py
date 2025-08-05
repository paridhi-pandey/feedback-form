import streamlit as st
import pandas as pd

# ---- Title & Header ----
st.title("📋 Feedback Form")
st.markdown("---")
st.header("✨ We value your feedback!")

st.text("Please fill out the form below to help us improve.")

st.markdown("### 👤 Personal Information")

# ---- User Input Fields ----
name = st.text_input("📝 Your Name")
age = st.number_input("🎂 Your Age", min_value=0, max_value=120, step=1)
email = st.text_input("📧 Your Email Address")

st.markdown("---")
st.markdown("### ⭐ Rate Your Experience")

# ---- Rating (Slider or Dropdown) ----
rating_method = st.selectbox("📊 Choose rating method", ["Slider", "Dropdown"])

if rating_method == "Slider":
    rating = st.slider("How would you rate your experience?", 1, 5)
else:
    rating = st.selectbox("How would you rate your experience?", [1, 2, 3, 4, 5])

st.markdown("---")

# ---- Submit Button ----
if st.button("✅ Submit Feedback"):
    if name and email:
        st.success("🎉 Thank you for your feedback!")

        # Displaying the collected info
        st.markdown("### 📄 Summary of Your Input")
        st.write(f"**👤 Name:** {name}")
        st.write(f"**🎂 Age:** {age}")
        st.write(f"**📧 Email:** {email}")
        st.write(f"**⭐ Rating:** {rating}")

        # Optional: Display as a table
        summary_df = pd.DataFrame({
            "Field": ["Name", "Age", "Email", "Rating"],
            "Value": [name, age, email, rating]
        })
        st.dataframe(summary_df)

    else:
        st.warning("⚠️ Please enter both your name and email to submit.")
