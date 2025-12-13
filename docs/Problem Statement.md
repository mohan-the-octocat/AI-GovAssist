# **AI Arogya Sahayak (WhatsApp Health Bot)**

## **1\. Problem Statement (Focus)**

Senior citizens (70+) need reliable, easy-to-access, and simple information on Central Government Health schemes (AB-PMJAY for Seniors, CGHS). Official sources are complex. A WhatsApp Bot eliminates the need for a new app download, using a highly familiar interface to deliver personalized scheme guidance and documentation help.

## **2\. Platform & Scope**

* **Platform:** WhatsApp Business API/Cloud API.  
* **Target:** Senior Citizens (70+) and their caregivers.  
* **Scope:** Focused exclusively on Central Government Health schemes: **Ayushman Bharat \- PM-JAY (Senior Citizens 70+ expansion)** and **Central Government Health Scheme (CGHS)**.

## **3\. Senior Citizen-Friendly UX/Design for WhatsApp (MANDATORY)**

Since a visual app UI is not possible, we must use structured text and interactive features to maximize clarity and readability.

| Principle | WhatsApp Implementation Detail | Rationale |
| :---- | :---- | :---- |
| **Simplified Interaction** | **Menu-Driven:** All core navigation starts with a clear, numbered menu. User replies with a single number (e.g., "1", "2"). | Reduces cognitive load and typing effort. |
| **High Clarity Text** | **Short Sentences/Bullets:** Responses must be broken into short paragraphs (max 2-3 lines) and bulleted lists. **Formatting:** Use **Bold** text heavily for keywords (e.g., **"Eligibility"**, **"₹5 Lakh"**). | Compensates for diminished vision and slower reading pace. |
| **Interactive Messages** | Use **Quick Reply Buttons** (WhatsApp feature) for all "Yes/No" or multiple-choice questions (e.g., Eligibility Check). | Replaces small touch targets; improves input accuracy and speed. |
| **Voice Note Input** | **Native Support:** The bot encourages users to send a **Voice Note** for their query instead of typing long sentences. The bot converts the note to text (speech-to-text) and generates the response. | Addresses reduced dexterity and typing difficulty. |
| **Clear Navigation Cues** | Every response must end with a clear instruction: "Reply **'MENU'** to go back to the main options." Use simple, clear emojis (e.g., 🏠 for Home, ❓ for Help). | Ensures the user is never stuck or confused about the next step. |

## **4\. AI Solution Concept (Conversational Flow)**

The AI engine must be programmed for short, guided interactions:

### **A. Initial Onboarding & Menu**

1. User sends "Hi" to the number.  
2. Bot replies with a Welcome Message and the Main Menu:

Hello\! I am your AI Arogya Sahayak (Health Assistant). I help seniors find information on Health Schemes.

Please reply with the number of your query:  
1️⃣ Check Eligibility (PM-JAY / CGHS)  
2️⃣ Hospital Finder  
3️⃣ Documents Needed  
4️⃣ Call Helpline

3. 

### **B. Guided Eligibility Check (Focus on AB PM-JAY)**

* **Flow:** If the user selects **1️⃣ Check Eligibility**, the bot uses Quick Reply Buttons for a rapid assessment:  
  * **Bot:** "Are you a retired Central Government Employee?" (Buttons: Yes / No)  
  * **Scenario A (CGHS):** If **Yes**, provide CGHS contact/links.  
  * **Scenario B (PM-JAY):** If **No**, ask: "Are you **70 years of age or older**?" (Buttons: Yes / No).  
  * If **Yes to 70+**, provide the simple eligibility rule for the Senior Citizen expansion: **"Eligibility is based only on being 70+ years old, regardless of income. You are likely eligible."**

### **C. Information Delivery**

* **Scheme Details:** When a scheme is chosen, information is delivered in clear, simple bullet points, often one point per message, to prevent long, overwhelming text blocks.  
  * Example: "The PM-JAY scheme provides a health cover of **₹5 Lakh** per family, per year, for cashless secondary and tertiary care hospitalization."

### **D. Hospital and Contact Support**

* The **2️⃣ Hospital Finder** must ask for the current city/pincode, and the response must provide the nearest empaneled hospital name, address, and a large, bold phone number for them to call directly.  
* The **4️⃣ Call Helpline** option immediately provides the National Helpline Number in a clear format, encouraging a voice call for immediate human assistance.

