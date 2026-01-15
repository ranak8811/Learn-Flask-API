# Flask API - Average Marks Calculator

A simple Flask web application that calculates the average of marks in three subjects (Math, Science, and History) and determines if the student has passed or failed. The application provides both a web interface and a JSON API.

## Features

- **Web Interface:** An easy-to-use form to input marks and see the calculated average and result.
- **API Endpoint:** A `/api/calculate` endpoint for programmatic access to the calculation logic.
- **Clear Results:** The result page clearly indicates a "Pass" or "Fail" status with the average score.
- **Styled UI:** The application has a clean and modern user interface.

## Folder Structure

```
.
├── app.py              # Main Flask application file containing all the routes and logic.
├── requirements.txt    # Python dependencies for the project.
├── flask_env/          # Virtual environment directory.
├── static/
│   └── style.css       # CSS stylesheet for the HTML templates.
└── templates/
    ├── index.html      # Home page of the application.
    ├── form.html       # Form for inputting marks.
    └── result.html     # Page to display the result.
```

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Prerequisites

You need to have the following software installed on your system:

- [Python 3.x](https://www.python.org/downloads/)
- [pip](https://pip.pypa.io/en/stable/installation/) (usually comes with Python)

### Installation

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/ranak8811/Learn-Flask-API.git
    cd Learn-Flask-API
    ```

2.  **Create and activate a virtual environment:**

    - **On macOS and Linux:**

      ```bash
      python3 -m venv flask_env
      source flask_env/bin/activate
      ```

    - **On Windows:**
      ```bash
      python -m venv flask_env
      flask_env\Scripts\activate
      ```

3.  **Install the dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## Usage

1.  **Run the Flask application:**

    ```bash
    python app.py
    ```

2.  **Access the application:**
    Open your web browser and navigate to `http://127.0.0.1:5000`.

## API Endpoints

The application exposes the following endpoints:

| Method | Endpoint            | Description                                                                                                                                      |
| ------ | ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `GET`  | `/`                 | Renders the home page (`index.html`).                                                                                                            |
| `GET`  | `/welcome`          | Returns a simple welcome message.                                                                                                                |
| `GET`  | `/calculate`        | Renders the form (`form.html`) to input marks.                                                                                                   |
| `POST` | `/calculate`        | Handles form submission, calculates the average, and displays the result on the `result.html` page.                                              |
| `POST` | `/api/calculate`    | **API endpoint.** Expects a JSON payload with `math`, `science`, and `history` marks. Returns a JSON response with the average score and result. |
| `GET`  | `/pass/<int:score>` | A page to indicate a passing result with the score.                                                                                              |
| `GET`  | `/fail/<int:score>` | A page to indicate a failing result with the score.                                                                                              |

### API Usage Example

You can use `curl` or any API client to interact with the `/api/calculate` endpoint.

**Request:**

```bash
curl -X POST http://127.0.0.1:5000/api/calculate \
-H "Content-Type: application/json" \
-d '{"math": 85, "science": 92, "history": 78}'
```

**Response:**

```json
{
  "average_score": 85.0,
  "result": "pass"
}
```

## Contributing

Contributions are welcome! If you have suggestions for improvements, please feel free to fork the repository and submit a pull request.
