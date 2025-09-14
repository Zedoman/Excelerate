# Excelerate: AI-Powered Excel Mock Interviewer

Excelerate is a web-based application designed to automate the initial screening of candidates for roles requiring advanced Microsoft Excel proficiency. It simulates a real interview by asking a series of questions and evaluating the candidate's responses in real-time, providing a score and feedback at the end.

## Key Features

*   **Structured Interview Flow:** A clean, conversational UI guides the candidate through a series of questions.
*   **Automated Evaluation:** The system uses a combination of objective checks and AI-powered scoring (via Google's Gemini model) to evaluate answers.
*   **Instant Feedback:** Upon completion, candidates receive a detailed report with their overall score, points earned, and feedback on each question.
*   **Transcript Storage:** Every interview is saved as a JSON transcript for review.

## Technology Stack

*   **Backend:** Flask
*   **Frontend:** HTML, Bootstrap 5, Vanilla JavaScript
*   **AI Evaluation:** Google Gemini 

## Getting Started

Follow these steps to run the application locally.

### 1. Prerequisites

*   Python 3.8+
*   A Google Gemini API Key.

### 2. Setup

1.  **Clone the repository** (if you haven't already):
    ```bash
    git clone <repository-url>
    cd <repository-directory>
    ```

2.  **Create the environment file:**
    Create a file named `.env` in the root of the project directory. This file will hold your API key.

3.  **Add your API Key to the `.env` file:**
    Open the `.env` file and add your Google Gemini API key as follows:
    ```
    GEMINI_API_KEY=your_api_key_here
    ```

4.  **Install dependencies:**
    It is recommended to use a virtual environment.
    ```bash
    pip install -r requirements.txt
    ```

### 3. Run the Application

1.  **Start the Flask server:**
    ```bash
    python main.py
    ```

2.  **Access the application:**
    Open your web browser and navigate to:
    [http://127.0.0.1:5000](http://127.0.0.1:5000)