# privacy_policy_app.py
import streamlit as st
from datetime import date

st.set_page_config(page_title="FAMIN AI - Privacy Policy", layout="centered")

st.title("FAMIN AI - Privacy Policy 🩷")
st.caption(f"Effective Date: {date.today().strftime('%B %d, %Y')}")

st.markdown("""
### 1. Introduction
FAMIN AI is a menstrual and health tracking application designed to help users understand and manage their menstrual cycles.  
Your privacy is extremely important to us. This Privacy Policy explains what information we collect, how we use it, and your rights.

---

### 2. Information We Collect
We may collect the following information when you use the app:
- **Personal Information:** Name, email (only if you create an account).
- **Health Data:** Period dates, symptoms, and notes related to your cycle.
- **Device Information:** App usage data, crash logs, and general analytics.
- **Optional Data:** Profile photo or other inputs you choose to share.

We **do not** collect sensitive data without your consent, and you can withdraw consent at any time through the app settings.

---

### 3. How We Use Your Data
We use the collected information to:
- Provide accurate period and fertility predictions.
- Personalize health insights and recommendations.
- Improve app performance and fix bugs.
- Communicate important updates or changes.

We do **not** sell your data to any third party.

---

### 4. Data Sharing
We may use trusted third-party services such as Firebase or Google Analytics for analytics and crash reporting.  
These services help us understand app performance and improve user experience.  
All shared data is anonymized or aggregated wherever possible.

---

### 5. Data Retention
We retain your data only as long as necessary to provide app functionality.  
If you delete your account, all associated data will be permanently erased from our systems.

---

### 6. Data Security
We use secure cloud storage and encryption to protect your data from unauthorized access.  
However, no method of transmission or storage is completely secure, and we cannot guarantee absolute security.

---

### 7. Your Rights
You can:
- Request deletion of your data.
- Export your data.
- Withdraw consent for data processing.
- Contact us anytime regarding privacy concerns.

To exercise these rights, email us at **privacy@faminai.com**.

---

### 8. Children's Privacy
FAMIN AI is intended for users aged **16 and above**.  
We do not knowingly collect data from anyone under 16.  
If we learn that a minor has provided personal data, it will be deleted immediately.

---

### 9. Changes to This Policy
We may update this Privacy Policy from time to time.  
Any changes will be reflected here with a new "Effective Date".

---

### 10. Contact Us
If you have any questions about this Privacy Policy or our data practices, please contact us at:

**Email:** manish.babycue@gmail.com   
**Developer:** FAMIN AI Team

---

FAMIN AI. All rights reserved.
""")
