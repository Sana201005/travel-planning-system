🌍 AI Travel Planning System

An intelligent web-based travel planning application that helps users create personalized travel itineraries based on their destination and trip duration. The system includes user authentication, itinerary generation, Google Maps route integration, and an AI-powered travel chatbot for travel assistance.


📌 Features

🔐 User Registration and Login System

✈️ Smart Travel Itinerary Generation

🗺️ Google Maps Route Integration

🤖 AI Travel Chatbot

📅 Day-wise Travel Planning

🌎 Multiple Destination Support

💻 Interactive and Responsive User Interface

🚪 Secure Logout Functionality


🛠️ Technologies Used

Frontend

HTML5

CSS3

JavaScript

Backend

Python

Flask

Database

SQLite


📂 Project Structure

Travel-Planning-System/
│
├── app.py

├── model.py

├── generator.py

├── data.py

│
├── templates/

│   ├── login.html

│   ├── signup.html

│   ├── home.html

│   ├── result.html

│   └── chat.html

└── README.md


🚀 How It Works

User Authentication

Users create an account using the signup page.
Registered users can log in securely.

Travel Planning

Enter source location, destination, and number of travel days.
The system automatically generates a day-wise itinerary.

Route Generation

Google Maps routes are generated for daily activities.
Users can open the route directly from the itinerary page.

Travel Chatbot

Users can interact with the chatbot using natural language.

Example:

"Plan a 3 day Goa trip with beaches and nightlife"

"I want a 5 day Manali adventure trip"


The chatbot extracts:

Destination

Number of days

Travel interests

and generates a customized itinerary.


📸 Screens

Login Page

User authentication interface


Signup Page

New user registration form


Home Page

Travel planning dashboard


Result Page

Day-wise itinerary with route generation


Chatbot Page

AI-based travel assistant


⚙️ Installation

Clone Repository

git clone https://github.com/Sana201005/travel-planning-system.git
cd travel-planning-system

Create Virtual Environment

python -m venv venv

Activate Environment

Windows

venv\Scripts\activate

Install Dependencies

pip install flask

Run Application

python app.py

Open:

http://127.0.0.1:5001


🎯 Supported Destinations

Mumbai

Goa

Delhi

Manali

Additional destinations can easily be added in the dataset.
