# Jaysone API Documentation

This document provides a comprehensive reference for the Jaysone Onboarding API.

## Authentication

All API requests (except login/registration if applicable) require a valid **Token**.
Include the token in the `Authorization` header:

```http
Authorization: Token <your_token_here>
```

You can obtain a token via the Django Admin/shell or auth endpoints (if configured).

## Testing Tools

### 1. Swagger UI (Interactive)
*   **URL:** `http://127.0.0.1:8000/api/docs/`
*   **Usage:** Open in your browser to test endpoints interactively.

### 2. Postman
*   **Import:** Use the `schema.yaml` file in the project root.
*   **Usage:** Drag and drop `schema.yaml` into Postman to create a pre-filled collection.

---

## Endpoints Reference

### Personal Details
Manage the user's basic profile information (PII is encrypted).

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/onboarding/personal-details/` | Retrieve generic personal details. |
| `POST` | `/api/onboarding/personal-details/` | Create or update personal details. |

**Example Request (POST):**
```json
{
  "first_name": "John",
  "last_name": "Doe",
  "phone_number": "1234567890",
  "pan_number": "ABCDE1234F",
  "aadhaar_number": "123412341234"
}
```

### Education Records
Manage multiple education entries (High School, University, etc.).

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/onboarding/education-records/` | List all education records. |
| `POST` | `/api/onboarding/education-records/` | Add a new education record. |
| `GET` | `/api/onboarding/education-records/{id}/` | Retrieve a specific record. |
| `PUT` | `/api/onboarding/education-records/{id}/` | Update a specific record. |
| `DELETE` | `/api/onboarding/education-records/{id}/` | Delete a record. |

### Work History
Manage past employment history.

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/onboarding/work-history/` | List all work entries. |
| `POST` | `/api/onboarding/work-history/` | Add a work entry. |
| `GET` | `/api/onboarding/work-history/{id}/` | Retrieve specific work detail. |

### Documents
Upload necessary onboarding documents.

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/onboarding/documents/` | List uploaded documents. |
| `POST` | `/api/onboarding/documents/` | Upload a new document (Multipart/Form-data). |

### Status & Submission
Check progress and finalize onboarding.

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/api/onboarding/status/` | Returns checkmarks for completed sections. |
| `POST` | `/api/onboarding/submit/` | Final submission. Locks the profile. |

---

## How to Test (cURL Examples)

**1. Get Personal Details:**
```bash
curl -X GET http://127.0.0.1:8000/api/onboarding/personal-details/ \
  -H "Authorization: Token YOUR_TOKEN" \
  -H "Content-Type: application/json"
```

**2. Check Status:**
```bash
curl -X GET http://127.0.0.1:8000/api/onboarding/status/ \
  -H "Authorization: Token YOUR_TOKEN"
```
