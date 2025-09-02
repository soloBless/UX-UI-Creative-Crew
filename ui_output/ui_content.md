### **Comprehensive UI Copy & Content for Aura Mental Health Companion App**

This document provides all UI copy, content, and guidelines for the Aura app, based on the provided wireframes and research insights.

---

### **1. Tone & Voice Guidelines**

The voice of Aura is a **Calm & Supportive Companion**. It is empathetic, non-judgmental, and reassuring. The tone adapts slightly based on context but always remains gentle and clear.

*   **Core Attributes:**
    *   **Empathetic:** We acknowledge and validate feelings without making assumptions. ("It's okay to feel this way.")
    *   **Reassuring:** We create a sense of safety and build trust. ("Your privacy is our top priority.")
    *   **Encouraging:** We gently guide users toward positive actions. ("Let's take a moment for you.")
    *   **Clear & Simple:** We use straightforward language, avoiding clinical jargon or overly complex sentences. This is crucial for accessibility and for users in distress.

*   **Guiding Principles:**
    *   **Write for clarity, not cleverness.** The goal is to reduce cognitive load.
    *   **Use "You" and "Your"** to speak directly to the user, creating a personal connection.
    *   **Empower, don't command.** Use invitational language (e.g., "Ready to begin?", "Explore your tools") instead of demanding imperatives.
    *   **Maintain a positive and hopeful framing**, even when discussing difficult topics.

---

### **2. Landing Page Content**

**[Hero Section]**

*   **Headline:** Find your calm. Your way.
*   **Sub-headline:** Aura is your personal companion for mental wellness. Understand your feelings, build mindful habits, and get support when you need it most.
*   **Primary CTA Button:** Start Your Free Trial
*   **Secondary Text Link:** Learn more about our commitment to your privacy.

**[Features Section]**

*   **Section Header:** A space designed entirely for you.

*   **Feature 1: AI-Powered Personalization**
    *   **Title:** Insights Just for You
    *   **Description:** Receive daily, personalized suggestions based on your mood and goals. From a morning meditation to a wind-down exercise, Aura helps you find what you need, right when you need it.

*   **Feature 2: Mood Tracking**
    *   **Title:** Understand Your Feelings
    *   **Description:** Gently log your mood and tag what’s influencing it. Our simple journal helps you see patterns over time, revealing triggers and celebrating your progress.

*   **Feature 3: Guided Journeys**
    *   **Title:** Grow at Your Own Pace
    *   **Description:** Explore curated programs designed by therapists to help you manage anxiety, improve sleep, and build self-compassion. Each session is a small step on your journey.

*   **Feature 4: Crisis Support**
    *   **Title:** Immediate Support is Here
    *   **Description:** In difficult moments, you're not alone. Instantly access quick coping tools or connect to a 24/7 crisis hotline with a single tap.

**[Final CTA Section]**

*   **Header:** Ready to begin your journey?
*   **Body Text:** Take the first step towards a more mindful life. Download Aura today and create a space that’s just for you.
*   **App Store Buttons:** [Placeholder for Apple App Store and Google Play Store badges]

---

### **3. In-App UI Copy & Microcopy**

#### **3.1 Onboarding / Privacy Tour Screen**

| Element | Copy | Accessibility & Inclusivity Note |
| :--- | :--- | :--- |
| **Header** | Welcome to Aura | Large, clear font for readability. |
| **Body Text** | A private, supportive space to help you navigate your feelings and find your balance. | Simple sentence structure (WCAG Understandable). |
| **Primary CTA Button** | Get Started | Clear action-oriented text. Sufficient touch target size. |
| **Secondary CTA Button** | Take a Privacy Tour | Prominently addresses user trust. Uses plain language. |
| **Privacy Tour Modal 1** | **Header:** Your Privacy Comes First.<br>**Body:** We believe your personal journey is just that—personal. Let's quickly review how we protect your data.<br>**Button:** Next | Transparent and trust-building language. |
| **Privacy Tour Modal 2** | **Header:** Your Data is Not For Sale.<br>**Body:** We never sell your personal data to advertisers or third parties. Ever.<br>**Button:** Next | Unequivocal and clear statement to build confidence. |
| **Privacy Tour Modal 3** | **Header:** You Are in Control.<br>**Body:** You can view, manage, or delete your data at any time from your account settings.<br>**Button:** Got It | Empowers the user by highlighting their control. |

#### **3.2 Home Screen (Personalized Dashboard)**

| Element | Copy | Accessibility & Inclusivity Note |
| :--- | :--- | :--- |
| **Header** | Good morning, [User Name]. | Personalized greeting. |
| **Mood Check-in Prompt** | How are you feeling right now? | Open and non-judgmental question. |
| **Mood Check-in Button** | Check In | Concise and clear CTA. |
| **Daily Insight Card Header** | Your Daily Insight | |
| **Daily Insight Card Body** | *Example 1:* Remember that progress isn't always linear. Be kind to yourself today.<br>*Example 2:* Taking just five minutes to breathe can change the course of your day. | AI-generated content should be vetted to ensure it's always supportive and never prescriptive. |
| **Recommendation Card Header** | For You Today | |
| **Recommendation Card Body** | A 5-minute meditation to help you find focus. | Specific, actionable, and includes duration to manage expectations. |
| **Section Header** | Explore Your Tools | |
| **Bottom Nav Label 1** | Home | `aria-label`: "Home Screen" |
| **Bottom Nav Label 2** | Progress | `aria-label`: "View Your Progress" |
| **Bottom Nav Label 3** | Tools | `aria-label`: "Tools and Resources" |
| **Bottom Nav Label 4** | Journal | `aria-label`: "Your Journal Entries" |

#### **3.3 Mood Tracking Input Screen**

| Element | Copy | Accessibility & Inclusivity Note |
| :--- | :--- | :--- |
| **Header** | How are you feeling today? | Reuses the familiar prompt from the home screen for consistency. |
| **Emoji Slider Label (Low End)** | Struggling | Simple, relatable term. |
| **Emoji Slider Label (High End)** | Great | |
| **Text Field Label** | What's on your mind? | |
| **Text Field Placeholder** | Add a note to remember this moment. (Optional) | Clarifies that this field is not required, reducing pressure. |
| **Tags Section Label** | What's influencing your mood? | |
| **Tags Placeholder** | e.g., work, sleep, relationships, exercise | Provides helpful examples. |
| **Primary CTA Button** | Save Entry | Clear and descriptive verb. |
| **Success Toast Message** | Your entry has been saved. | Confirms the user's action was successful. |

#### **3.4 Guided Journey / Meditation Screen**

| Element | Copy | Accessibility & Inclusivity Note |
| :--- | :--- | :--- |
| **Journey Title** | 7 Days of Mindful Mornings | |
| **Session Title** | Day 1: The Power of Breath | Clear, descriptive title. |
| **Session Description** | In this 5-minute session, we'll explore a simple breathing technique to help you start your day with intention and calm. | Manages expectations by stating length and purpose. |
| **Duration Label** | 5 MIN | |
| **Background Sound Label** | Background Sound | |
| **Sound Options** | Rain, Ocean, Forest, White Noise, None | "None" option is crucial for users with sensory sensitivities. |
| **Primary CTA Button** | Begin Session | |
| **In-Session Button** | Pause | `aria-label`: "Pause Session" |
| **Post-Session Header** | Session Complete | |
| **Post-Session Body** | You took a moment for yourself. Well done. | Positive reinforcement that focuses on the action, not the outcome. |

#### **3.5 Crisis Protocol / SOS Screen**

| Element | Copy | Accessibility & Inclusivity Note |
| :--- | :--- | :--- |
| **Header** | You are not alone. Help is available. | Immediately reassuring. High-contrast text for visibility. |
| **Sub-header** | If you believe you are in immediate danger, please call your local emergency services. | Critical safety information presented clearly. |
| **Primary CTA Button** | **SOS: Get Support Now** | Uses "SOS" for immediate recognition. Action-oriented text. Large, high-contrast button. |
| **SOS Confirmation Modal Header**| Connect to Support | |
| **SOS Confirmation Modal Body** | We can connect you to the National Crisis and Suicide Lifeline. It's free, confidential, and available 24/7. | Provides clear information about the service. |
| **SOS Modal Primary CTA** | Call the Lifeline | `aria-label`: "Call the National Crisis and Suicide Lifeline" |
| **SOS Modal Secondary CTA** | No, show me coping tools | Provides an alternative for users not ready to call. |
| **Coping Tools Header** | Quick Coping Tools | |
| **Tool 1 Title** | 5-4-3-2-1 Grounding | A recognized technique. |
| **Tool 1 Description** | Use your senses to ground yourself in the present moment. | |
| **Tool 2 Title** | Box Breathing | |
| **Tool 2 Description** | A 4-part breathing exercise to calm your body and mind. | |

#### **3.6 Progress / Analytics Screen**

| Element | Copy | Accessibility & Inclusivity Note |
| :--- | :--- | :--- |
| **Header** | Your Journey | Framed positively as a "journey" rather than "performance". |
| **Date Range Selector** | This Week / This Month / All Time | Standard, easily understood labels. |
| **Chart Title** | Mood Over Time | |
| **Chart Alt-Text** | A line chart showing your average mood score from [start date] to [end date]. | All data visualizations must have descriptive alt-text. |
| **Tags Chart Title** | Your Most Common Tags | |
| **Heatmap Calendar Header** | Mood Calendar | |
| **AI Insight Header** | A Pattern We've Noticed | |
| **AI Insight Body** | It looks like 'exercise' and 'good sleep' often appear on days you feel great. You've also logged your mood for 5 days in a row! | Non-judgmental, data-driven, and encouraging. |
| **Toggle Label** | Dark Mode | |

#### **3.7 Tools & Resources Screen**

| Element | Copy | Accessibility & Inclusivity Note |
| :--- | :--- | :--- |
| **Header** | Tools & Resources | |
| **Search Bar Placeholder** | Search for meditations, exercises... | Guides the user on what they can search for. |
| **Category Header 1** | Guided Journeys | |
| **Category Header 2** | Meditations | |
| **Category Header 3** | Breathing Exercises | |
| **Tool Card Title** | Mindful Walking | |
| **Tool Card Description** | A 10-minute audio guide for practicing mindfulness on the move. | |
| **Toggle Label** | Dark Mode | |

---

### **4. User Flow & System Messages**

#### **User Flow Supporting Copy (Initial Setup after Onboarding)**

*   **Screen 1 Header:** Let's create your personal space.
*   **Screen 1 Field Label:** What name should we use in the app?
*   **Screen 1 Field Placeholder:** Your preferred name
*   **Screen 1 Button:** Next

*   **Screen 2 Header:** What brings you to Aura?
*   **Screen 2 Sub-header:** Select all that apply. This helps us personalize your experience.
*   **Screen 2 Options (Checkboxes):**
    *   Manage stress and anxiety
    *   Improve sleep
    *   Build self-esteem
    *   Process difficult feelings
    *   Practice mindfulness
    *   I'm just exploring
*   **Screen 2 Button:** Finish Setup

#### **Error Messages & Tooltips**

| Context | Message | Tone & Rationale |
| :--- | :--- | :--- |
| **Form Validation (Email)** | Oops, that email doesn't look quite right. Please check it for typos. | Friendly, non-accusatory. Offers a helpful suggestion. |
| **Form Validation (Password)** | For your security, your password needs to be at least 8 characters long. | Explains the "why" behind the requirement. |
| **Network Error** | We can't seem to connect. Please check your internet connection and try again. | Clear, provides a potential solution, and avoids technical jargon. |
| **Server Error** | Something went wrong on our end. We're working on it—please try again in a few moments. | Takes responsibility for the error and manages expectations. |
| **Tooltip (Progress Screen)** | **Hover over chart:** This chart shows your average mood rating over the selected time period. | Provides helpful context for complex UI elements without cluttering the screen. |

---

### **5. Global Accessibility & Inclusivity Notes**

*   **Plain Language:** All copy is written to a Grade 8 reading level to maximize comprehension for a wide audience, including those experiencing cognitive fog or distress.
*   **Descriptive Links & Buttons:** CTAs and links clearly describe their function (e.g., "Save Entry" instead of "Submit"). This helps screen reader users understand the outcome of an action.
*   **Inclusive Language:** All copy is gender-neutral. User-facing content defaults to "they/them" when necessary and asks for a "preferred name" during setup to respect user identity.
*   **Alt-Text:** All meaningful images, icons, and data visualizations must have descriptive alt-text implemented to be accessible to screen reader users.
*   **Content Warnings:** For guided journeys that may touch on sensitive topics, a content warning should be included in the description (e.g., "This session mentions themes of grief.").