# AI Study Plan Generator

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

An intelligent study planning application that leverages Google's Gemini AI to create personalized, structured study plans based on user-defined parameters such as subject, syllabus, exam date, and daily study hours.

## Demo Screenshot

![Demo Screenshot](demo.png)

## Table of Contents

- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Testing](#testing)
- [Contributing](#contributing)
- [License](#license)

## Features

- **AI-Powered Planning**: Utilizes Google's Gemini AI for generating intelligent study plans
- **RESTful API**: Built with FastAPI for robust backend services
- **Web Interface**: Simple HTML/CSS/JavaScript frontend for easy interaction
- **Input Validation**: Comprehensive validation for all user inputs
- **Structured Output**: Organized daily study plans with topics and time allocation
- **Health Check**: Built-in API health monitoring endpoint

## Prerequisites

- Python 3.8 or higher
- A valid Google Gemini API key
- Internet connection for AI API calls

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd hacthon-2k26
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv myenv
   source myenv/bin/activate  # On Windows: myenv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. **Environment Variables:**
   - Copy the example environment file:
     ```bash
     cp .env.example .env
     ```
   - Edit [.env](.env) and add your Gemini API key:
     ```
     GEMINI_API_KEY=your_actual_gemini_api_key_here
     ```

2. **Verify Installation:**
   - Ensure all dependencies are installed correctly
   - Confirm your API key is valid and has sufficient quota

## Usage

### Running the Application

1. **Start the Backend Server:**
   ```bash
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```
   The API will be accessible at `http://localhost:8000`

2. **Access the Frontend:**
   - Open [frontend/index.html](frontend/index.html) in your web browser
   - Fill in the study plan parameters
   - Submit to generate your personalized study plan

### Example Usage

```javascript
// Frontend form submission example
const formData = {
  subject: "Mathematics",
  syllabus: ["Algebra", "Calculus", "Geometry"],
  exam_date: "2024-12-31",
  daily_study_hours: 4
};
```

## API Documentation

### Base URL
```
http://localhost:8000
```

### Endpoints

#### POST /planner
Generates a personalized study plan.

**Request Body:**
```json
{
  "subject": "string",
  "syllabus": ["string"],
  "exam_date": "YYYY-MM-DD",
  "daily_study_hours": "integer (1-12)"
}
```

**Response:**
```json
{
  "planID": "string",
  "subject": "string",
  "dailyPlan": [
    {
      "day": "integer",
      "date": "YYYY-MM-DD",
      "topics": ["string"],
      "hours": "integer"
    }
  ],
  "note": "string"
}
```

**Status Codes:**
- `200`: Success
- `400`: Bad Request (validation error)
- `500`: Internal Server Error

#### GET /health
Health check endpoint.

**Response:**
```json
{
  "status": "healthy"
}
```

## Project Structure

```
hacthon-2k26/
├── README.md
├── requirements.txt
├── .env.example
├── response.json
├── backend/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── models.py            # Pydantic models
│   ├── ai/
│   │   └── gemini_client.py # Gemini AI client
│   └── services/
│       └── study_plan_service.py
├── frontend/
│   ├── index.html
│   ├── app.js
│   └── style.css
├── myenv/                   # Virtual environment
└── test.py                  # Test script
```

## Testing

Run the included test script to verify API functionality:

```bash
python test.py
```

This will test the study plan generation endpoint with sample data.

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

Please ensure your code follows the existing style and includes appropriate tests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

**Note:** This application requires a valid Gemini API key. Ensure you have appropriate API access and monitor your usage to avoid unexpected charges.