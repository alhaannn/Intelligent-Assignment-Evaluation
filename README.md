# 🎓 AI-Based Intelligent Assignment Evaluation System

[![Django](https://img.shields.io/badge/Django-6.0.2-green.svg)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Maintenance](https://img.shields.io/badge/Maintained%3F-yes-green.svg)](https://github.com/alhaannn/Intelligent-Assignment-Evaluation/graphs/commit-activity)

An intelligent full-stack web application designed to revolutionize assignment grading. By leveraging AI models and heuristic algorithms, this system automates the evaluation process, analyzing content quality, relevance, and originality to provide structured grading and meaningful feedback to students.

---

## 🌟 Key Features

### 🎓 For Instructors & Admins
- **Flexible Assignment Creation**: Create assignments with custom deadlines, descriptions, and reference materials.
- **Dynamic Rubric Builder**: Design detailed grading rubrics with weighted criteria (e.g., Content: 30%, Grammar: 20%).
- **Automated Grading**: Instantaneously grade submissions using a hybrid approach (Rule-based + AI).
- **Plagiarism Detection**: built-in system to compare submissions against reference materials and previous student work.
- **Analytics Dashboard**: Visualize class performance with charts, score distributions, and outlier detection.
- **Review & Override**: Manually review AI-generated grades and provide additional comments.

### 📚 For Students
- **Easy Submission Interface**: Clean, distraction-free writing environment.
- **Instant Feedback**: Receive immediate, detailed feedback on strengths and areas for improvement.
- **Performance Tracking**: View history of submissions and track progress over time.
- **Fairness Assurance**: Objective grading based on predefined rubrics.

### 🧠 Core Technology
- **Text Preprocessing**: Advanced cleaning, tokenization, and stop-word removal.
- **Semantic Analysis**: Keyword overlap and semantic similarity checks.
- **AI Integration**: Optional OpenAI GPT-4 integration for deep semantic understanding (configurable).
- **Heuristic Algorithms**: Robust fallback scoring mechanisms that potentialize zero-cost operation.

---

## 🚀 Getting Started

Follow these instructions to get the project up and running on your local machine for development and testing purposes.

### Prerequisites

- **Python**: Version 3.9 or higher
- **pip**: Python package installer
- **Git**: Version control system

### 🛠️ Installation & Setup

1.  **Clone the repository**
    ```bash
    git clone https://github.com/alhaannn/Intelligent-Assignment-Evaluation.git
    cd Intelligent-Assignment-Evaluation
    ```

2.  **Create and activate a virtual environment**
    *   **Windows:**
        ```bash
        python -m venv venv
        venv\Scripts\activate
        ```
    *   **macOS/Linux:**
        ```bash
        python3 -m venv venv
        source venv/bin/activate
        ```

3.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```
    *(Note: If `requirements.txt` is missing, use `pip install django` as a minimal setup, then freeze: `pip freeze > requirements.txt`)*

4.  **🔒 Configuration & Private Credentials**

    This project requires sensitive information (like API keys and secrets) to be stored securely. **Do not hardcode these in your files.**

    1.  **Create your environment file:**
        Duplicate the `.env.example` file and rename it to `.env`.
        ```bash
        # Windows
        copy .env.example .env
        # macOS/Linux
        cp .env.example .env
        ```

    2.  **Add your credentials to `.env`:**
        Open the `.env` file in your text editor and fill in the values:
        ```env
        # SECURITY WARNING: keep the secret key used in production secret!
        DJANGO_SECRET_KEY=your-secure-random-secret-key

        # Set to True for development, False for production
        DEBUG=True

        # Allowed hosts (add your domain for production)
        ALLOWED_HOSTS=localhost,127.0.0.1

        # OpenAI API Key (Optional but Recommended for Enhanced Grading)
        # Get your key at: https://platform.openai.com/api-keys
        OPENAI_API_KEY=sk-your-openai-api-key-here
        ```
        > **Note:** The `OPENAI_API_KEY` is optional. If left blank, the system works perfectly using internal heuristic algorithms at zero cost.

5.  **Initialize the Database**
    ```bash
    python manage.py migrate
    ```

6.  **Load Demo Data (Optional)**
    Populate the database with sample assignments, rubrics, and students to test the system immediately.
    ```bash
    python manage.py load_demo_data
    ```

7.  **Create an Admin User**
    ```bash
    python manage.py createsuperuser
    ```

8.  **Run the Server**
    ```bash
    python manage.py runserver
    ```

    Open your browser and navigate to:
    - **Home**: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
    - **Admin Panel**: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

---

## 📂 Project Structure

A quick guide for developers to understand the codebase organization.

```
Intelligent-Assignment-Evaluation/
├── assignment_eval/          # Main project configuration (settings, urls, wsgi)
├── evaluator/                # Core application logic
│   ├── services/             # Business logic layer
│   │   ├── ai_grader.py      # AI scoring & heuristic algorithms
│   │   ├── plagiarism.py     # Similarity detection logic
│   │   └── analytics.py      # Statistical analysis for dashboards
│   ├── models.py             # Database schema (Assignment, Submission, Rubric)
│   ├── views.py              # Request handlers & controllers
│   ├── templates/            # HTML frontend templates
│   └── static/               # CSS, JavaScript, and assets
├── .env                      # Local environment variables (GitIgnored)
├── db.sqlite3                # SQLite database (GitIgnored)
└── manage.py                 # Django command-line utility
```

---

## 💡 How it Works (Under the Hood)

1.  **Submission**: A student submits text for an assignment.
2.  **Preprocessing**: The text is cleaned, normalized, and tokenized (removing stop words).
3.  **Analysis**:
    - **Relevance**: Checks semantic overlap with the assignment description.
    - **Quality**: Analyzes vocabulary richness, sentence structure, and length.
    - **Originality**: Compares against a database of reference texts to detect plagiarism.
4.  **Grading**:
    - **Heuristic**: Applies weighted rubric rules to the analyzed metrics.
    - **AI (Optional)**: Sends the prompt to OpenAI for a qualitative assessment and justification.
5.  **Feedback**: Generates constructive comments based on the score breakdown.

---

## 🤝 Contributing

Contributions make the open-source community an amazing place to learn, inspire, and create. Any contributions you make are **greatly appreciated**.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for more information.

---

## 📬 Contact

Project Link: [https://github.com/alhaannn/Intelligent-Assignment-Evaluation](https://github.com/alhaannn/Intelligent-Assignment-Evaluation)

---

<p align="center">Made with ❤️ for Education</p>
