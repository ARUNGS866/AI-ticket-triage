🎫 AI Ticket Triage System

An AI-powered support ticket management system built with FastAPI, PostgreSQL, and JWT authentication.
The system automatically classifies tickets, assigns teams, and supports role-based access control for Admins, Agents, and Users.

Designed with production-ready architecture, defensive APIs, and scalable patterns suitable for enterprise use.

🚀 Features
🔐 Authentication & Authorization

JWT-based authentication

Role-based access control:

Admin – View all tickets

Agent – View tickets assigned to them

User – Create tickets & view their own

🤖 AI-Powered Ticket Classification

Automatically classifies tickets using LLM:

Priority: Critical / High / Medium / Low

Category: Billing / Technical / Account / Feature

Sentiment: Angry / Neutral / Happy

Team assignment based on ticket category

📋 Ticket Management

Create support tickets

View:

All tickets (Admin)

Assigned tickets (Agent)

Personal tickets (User)

Ticket lifecycle:

Open → In Progress → Resolved → Closed

⚙️ Engineering Best Practices

Dependency Injection

SQLAlchemy ORM (2.x)

Pydantic v2 schemas

Defensive API error handling

Environment-based configuration

Clean modular architecture

🏗️ Tech Stack
Layer	Technology
API Framework	FastAPI
Database	PostgreSQL
ORM	SQLAlchemy 2.x
Auth	JWT (python-jose)
AI	OpenAI API
Server	Uvicorn
Validation	Pydantic v2
📁 Project Structure
app/
├── main.py
├── core/
│   ├── database.py
│   ├── security.py
│   └── deps.py
├── models/
│   ├── user.py
│   └── ticket.py
├── schemas/
│   ├── ticket.py
│   └── auth.py
├── routes/
│   ├── tickets.py
│   └── auth.py
├── services/
│   ├── ai_classifier.py
│   └── team_router.py
└── requirements.txt

🔑 Roles & Permissions
Role	Permissions
Admin	View all tickets
Agent	View tickets assigned to them
User	Create tickets, view own tickets
📡 API Endpoints
Auth
POST /auth/login

Tickets
POST   /tickets          # Create ticket (JWT required)
GET    /tickets/my       # Tickets created by user
GET    /tickets/assigned # Tickets assigned to agent
GET    /tickets/all      # Admin only

⚠️ Error Handling Strategy

401 Unauthorized – Invalid or missing JWT

403 Forbidden – Role-based access violation

404 Not Found – Ticket not found

400 Bad Request – Invalid state (e.g., already closed ticket)

“Defensive APIs with clear HTTP error semantics.”

🔧 Setup Instructions
1️⃣ Clone Repository
git clone <repo-url>
cd ai-ticket-triage

2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Environment Variables

Create a .env file:

DATABASE_URL=postgresql://user:password@localhost:5432/ai_ticket
OPENAI_API_KEY=your_openai_key

5️⃣ Run Application
uvicorn app.main:app --reload


Open Swagger UI:

http://127.0.0.1:8000/docs