# Temperature Converter Microservice

## Description

This microservice provides a REST API that converts temperatures between Fahrenheit and Celsius. It also returns a description label for the temperature.

All communication occurs over HTTP using JSON.

Base URL:

```
http://localhost:5001
```

---

# Communication Contract

All requests and responses use:

```
Content-Type: application/json
```

---

# Endpoint — Convert Temperature

## Request

```
GET /convert
```

## Query Parameters

- `value` (required) — the temperature to convert
- `to` (optional) — unit to convert to: `C` or `F` (defaults to `C`)

## Successful Response (200 OK)

```json
{
    "success": true,
    "fahrenheit": 72.0,
    "celsius": 22.2,
    "description": "Comfortable"
}
```

## Error Response (400 Bad Request)

```json
{
    "success": false,
    "error": "Invalid value 'abc'. Must be a number."
}
```

---

# How to Programmatically REQUEST Data

## Using curl (Terminal Example)

### Fahrenheit to Celsius

```bash
curl "http://localhost:5001/convert?value=72&to=C"
```

### Celsius to Fahrenheit

```bash
curl "http://localhost:5001/convert?value=0&to=F"
```

---

## Using Python (requests library)

```python
import requests

url = "http://localhost:5001/convert"

response = requests.get(url, params={"value": 72, "to": "C"})
print(response.status_code)
print(response.json())
```

---

# How to Programmatically RECEIVE Data

All responses are returned as JSON.

To receive and use the response:

1. Check the HTTP status code.
2. Parse the JSON.
3. Use the `fahrenheit`, `celsius`, or `description` fields.

## Example (Python)

```python
response = requests.get(url, params={"value": 72, "to": "C"})

if response.status_code == 200:
    data = response.json()
    if data["success"]:
        print("Fahrenheit:", data["fahrenheit"])
        print("Celsius:", data["celsius"])
        print("Description:", data["description"])
else:
    print("Error:", response.json()["error"])
```

---

# UML Sequence Diagram — Fahrenheit to Celsius

```mermaid
sequenceDiagram
    participant Client
    participant TempConverter

    Client->>TempConverter: GET /convert?value=72&to=C

    TempConverter->>TempConverter: Validate input
    TempConverter->>TempConverter: Convert F to C

    TempConverter-->>Client: HTTP 200 OK\nJSON { success: true, fahrenheit: 72, celsius: 22.2, description: "Comfortable" }

    Client->>Client: Parse JSON\nDisplay converted temperature
```

---

# UML Sequence Diagram — Celsius to Fahrenheit

```mermaid
sequenceDiagram
    participant Client
    participant TempConverter

    Client->>TempConverter: GET /convert?value=0&to=F

    TempConverter->>TempConverter: Validate input
    TempConverter->>TempConverter: Convert C to F

    TempConverter-->>Client: HTTP 200 OK\nJSON { success: true, celsius: 0, fahrenheit: 32, description: "Freezing" }

    Client->>Client: Parse JSON\nDisplay converted temperature
```

---

# UML Sequence Diagram — Error Flow

```mermaid
sequenceDiagram
    participant Client
    participant TempConverter

    Client->>TempConverter: GET /convert?value=abc

    TempConverter->>TempConverter: Validate input - fails

    TempConverter-->>Client: HTTP 400 Bad Request\nJSON { success: false, error: "Invalid value 'abc'..." }

    Client->>Client: Display error message
```
