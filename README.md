# Election Polling Portal

A Python-based Election Polling Portal built using Tkinter. The application provides a graphical interface for voter registration, voter login, voting, candidate management, and viewing election results.

## Features

- Admin login
- Voter registration and login
- Candidate selection and voting
- One-vote-per-user restriction
- Candidate management (add and remove candidates)
- Election results display
- Recent voting history
- Graphical user interface using Tkinter

## Technologies Used

- Python
- Tkinter
- Pillow (PIL)

## Project Structure

```text
Election-Polling-Portal/
├── election_polling_portal.py
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Run

### 1. Install Python

Download and install Python if it is not already installed.

### 2. Install dependencies

Open a terminal inside the project folder and run:

```bash
pip install -r requirements.txt
```

### 3. Run the application

```bash
python election_polling_portal.py
```

## Application Modules

- **Admin Module:** Manage candidates and view election results.
- **Voter Module:** Register, log in, and cast votes.
- **Voting Module:** Allows voters to select candidates and submit votes.
- **Results Module:** Displays candidate vote counts and election results.

## Project Purpose

This project demonstrates GUI development with Python, event handling, user authentication, and basic voting-system logic.

## Disclaimer

This is an academic/demo project and is not intended for use in real-world elections.
