# GOIT Python Web HW08

REST API for storing and managing contacts.

## Description

This API allows users to create, read, update, delete, and search contacts.  
It also supports getting a list of contacts whose birthdays are within the next 7 days.

## Features

- Create a new contact
- Get all contacts
- Get one contact by ID
- Update an existing contact
- Delete a contact
- Search contacts by first name, last name, or email
- Get contacts with birthdays in the next 7 days
- Swagger documentation

## Contact Fields

Each contact contains:

- First name
- Last name
- Email
- Phone number
- Birthday
- Additional data

## Project Structure

```text
goit-pythonweb-hw-08/
│
├── conf/
│   └── db.py
│
├── repository/
│   └── contacts.py
│
├── routes/
│   └── contacts.py
│
├── models.py
├── schemas.py
├── main.py
├── docker-compose.yml
├── requirements.txt
├── .gitignore
└── README.md
```

## How to Run

### 1. Clone the repository

```bash
git clone https://github.com/osovetovs/goit-pythonweb-hw-08.git
cd goit-pythonweb-hw-08
```

### 2. Create and activate virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start PostgreSQL with Docker Compose

```bash
docker compose up -d
```

### 5. Run the API

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## Database Configuration

The project uses PostgreSQL with the following local Docker configuration:

```text
Database: hw08
User: postgres
Password: 567234
Host: localhost
Port: 5432
```

Connection string used in the project:

```text
postgresql+psycopg2://postgres:567234@localhost:5432/hw08
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Health check |
| `POST` | `/contacts/` | Create a new contact |
| `GET` | `/contacts/` | Get all contacts |
| `GET` | `/contacts/{contact_id}` | Get one contact by ID |
| `PUT` | `/contacts/{contact_id}` | Update a contact |
| `DELETE` | `/contacts/{contact_id}` | Delete a contact |
| `GET` | `/contacts/birthdays` | Get contacts with birthdays in the next 7 days |

## Search Contacts

Contacts can be searched using query parameters:

```text
GET /contacts/?first_name=John
GET /contacts/?last_name=Doe
GET /contacts/?email=john
```

Example:

```text
http://127.0.0.1:8000/contacts/?first_name=John
```

## Example Contact JSON

```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john.doe@example.com",
  "phone": "+1234567890",
  "birthday": "1995-05-12",
  "additional_data": "Test contact"
}
```

## Example Response

```json
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john.doe@example.com",
  "phone": "+1234567890",
  "birthday": "1995-05-12",
  "additional_data": "Test contact",
  "id": 1
}
```

## Stop PostgreSQL

```bash
docker compose down
```