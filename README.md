# Address Book API

A FastAPI-based Address Book API that supports CRUD operations and nearby address search using geographic coordinates.

---

# Features

- Create a new address
- Retrieve all addresses
- Retrieve address by ID
- Update address details
- Delete an address
- Search nearby addresses using latitude and longitude
- Distance calculation using Haversine formula
- SQLite database integration
- SQLAlchemy ORM support
- Pydantic validation
- Interactive Swagger API documentation
- Logging support

---

# Tech Stack

- FastAPI
- SQLite
- SQLAlchemy
- Pydantic
- Uvicorn

---

# Installation & Setup

## 1. Clone the Repository

```bash
git clone <repository-url>
cd address-book
```

---

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# How to Run the Application

Start the FastAPI server using:

```bash
uvicorn app.main:app --reload
```

---

# Application URLs

## Base URL

```text
http://127.0.0.1:8000
```

## Swagger Documentation

```text
http://127.0.0.1:8000/docs
```
---

# API Endpoints

| POST | `/addresses/` | Create a new address |
| GET | `/addresses/` | Retrieve all addresses |
| GET | `/addresses/{id}` | Retrieve address by ID |
| PUT | `/addresses/{id}` | Update an address |
| DELETE | `/addresses/{id}` | Delete an address |
| GET | `/addresses/nearby` | Search nearby addresses |

---

# Sample Request Body

## Create Address

```json
{
  "name": "Vishnu",
  "street": "MG Road",
  "city": "Kochi",
  "state": "Kerala",
  "country": "India",
  "postal_code": "682001",
  "latitude": 9.9312,
  "longitude": 76.2673
}
```

---

# Nearby Search Example

```text
/addresses/nearby?latitude=9.9312&longitude=76.2673&distance_km=50
```

---

# Validation Features

The API includes validation for:

- Latitude range (-90 to 90)
- Longitude range (-180 to 180)
- Positive distance values
- Required request fields
- String length validation

---

# Logging

Application logs important events such as:

- Address creation
- Address deletion
- Warnings
- Errors

Example log:

```text
2026-05-20 10:50:11 - INFO - Address created with ID 1
```

---

# Distance Calculation

Nearby address search uses the Haversine Formula to calculate the distance between geographic coordinates.

This provides accurate Earth-surface distance calculations in kilometers.

---

# Running Tests

The project includes basic API test cases using `pytest` and FastAPI `TestClient`.

## Run Tests

```bash
python -m pytest
```

## Included Test Cases

- Root endpoint test
- Create address API test
- Get all addresses API test
- Invalid latitude validation test
- Nearby address search API test

# Future Improvements

- PostgreSQL integration
- Docker support
- Authentication & authorization
- Pagination
- Alembic migrations
- Geospatial indexing
- Environment variable configuration

---

# Author

Vishnu Haridas