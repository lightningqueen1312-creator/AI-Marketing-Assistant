AI Marketing Assistant

Overview

AI Marketing Assistant is an end-to-end Generative AI application built using Google Gemini API and Streamlit. The application uses advanced prompt engineering techniques to generate high-quality marketing content such as blog posts, marketing emails, and social media posts.

This project demonstrates how Generative AI can solve real-world business problems by helping marketing teams create professional content quickly and efficiently.


Project Objective

To design and implement a complete Generative AI application that uses advanced prompt engineering techniques to solve a real-world business problem.



 Expected Outcomes

* End-to-end experience building production-style Generative AI systems
* Strong industry-grade Generative AI capstone project
* Deep understanding of prompt engineering best practices
* Practical experience with Gemini API integration
* Job relevance for Prompt Engineer, Generative AI Engineer, and AI Product Developer roles



 Features

* Blog Content Generation
* Marketing Email Generation
* Social Media Post Generation
* Google Gemini API Integration
* Advanced Prompt Engineering
* User-Friendly Streamlit Interface
* Customizable Audience and Tone Selection

 Technologies Used

* Python
* Streamlit
* Google Gemini API
* Python Dotenv


Project Structure


AI-Marketing-Assistant/

├── app.py
├── ai_engine.py
├── prompt_templates.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env

Installation

 1. Clone the Repository

git clone https://github.com/YOUR_USERNAME/AI-Marketing-Assistant.git
cd AI-Marketing-Assistant


 2. Create a Virtual Environment

python -m venv venv


 3. Activate the Virtual Environment

 Windows

venv\Scripts\activate


4. Install Required Libraries

python -m pip install streamlit google-generativeai python-dotenv

 5. Create Environment File

Create a file named `.env` in the project root folder.

Add the following:

GOOGLE_API_KEY=YOUR_GEMINI_API_KEY


 6. Run the Application

streamlit run app.py


 7. Open in Browser

http://localhost:8501


How It Works

1. User selects a content type.
2. User enters a topic.
3. User specifies the target audience.
4. User chooses the desired tone.
5. Prompt templates generate structured prompts.
6. Gemini API processes the prompt.
7. Generated content is displayed through Streamlit.


 Prompt Engineering Techniques Used

Role Prompting

Assigns a professional role to the AI.

Example:

You are a professional content writer.

Context Prompting

Provides topic and audience information.

Example:

Topic: Generative AI in Healthcare
Audience: Hospital Administrators


 Constraint Prompting

Defines content requirements and structure.

Example:

Include title, introduction, benefits, conclusion and call to action.


 Structured Output Prompting

Ensures organized and professional content generation.


Sample Use Cases

 Blog Generation

* AI in Healthcare
* Cloud Computing for Small Businesses
* Cybersecurity Best Practices

 Email Marketing

* Product Launch Campaigns
* Promotional Offers
* Customer Engagement Emails

 Social Media Content

* Product Promotions
* Event Announcements
* Brand Awareness Campaigns


Learning Outcomes

* Generative AI Application Development
* Prompt Engineering Best Practices
* Gemini API Integration
* Streamlit Application Development
* Business Problem Solving with AI
* Production-Style Project Architecture



Future Enhancements

* Content History Management
* PDF Export
* Multi-Language Support
* SEO Optimization Suggestions
* Analytics Dashboard
* Team Collaboration Features

 Author

Developed as an Industry-Ready End-to-End Generative AI Application using Advanced Prompt Engineering and Google Gemini API.
