# Medical Advisor – Python OOP University Project

## About the Project

Medical Advisor is a university project created to practise and demonstrate fundamental **Python Object-Oriented Programming (OOP)** concepts and basic data-structure practices.

It is a small Tkinter desktop application. Users can explore general wellness tips, select a predefined symptom category, choose symptoms, and view general self-care information.

The main purpose is educational: to understand how Python classes, objects, methods, encapsulation, lists, dictionaries, validation, and modular programming work together in a practical application.

## Learning Objectives

This project demonstrates:

- **Classes and Objects:** Creating classes such as `MedicalKnowledgeBase`, `MedicalAdvisorService`, and `MedicalAdvisorApp`.
- **Constructors:** Initializing objects and their attributes through `__init__()`.
- **Encapsulation:** Keeping related data and operations inside classes.
- **Methods:** Dividing program behaviour into reusable methods.
- **Lists and Dictionaries:** Storing categories, symptoms, wellness tips, and self-care information.
- **Conditional Statements and Loops:** Making decisions and displaying collections of data.
- **Input Validation:** Checking scenario names, symptom selections, and severity values.
- **Exception Handling:** Raising and handling `ValueError` for invalid input.
- **Modular Programming:** Separating data/business logic from the graphical user interface.
- **GUI Development:** Building a desktop interface with Tkinter.
- **Unit Testing:** Testing the service layer with Python's built-in `unittest` framework.

## Features

1. Daily wellness tips.
2. Predefined emergency warning signs.
3. Symptom category selection.
4. Symptom selection with validation.
5. Discomfort severity scale (1–10).
6. General self-care information.
7. Separate data, service, and interface modules.
8. Unit tests for the application's core logic.

## Project Structure

```text
medical-advisor-/
|
|-- medical advisor bot.py    # Backward-compatible application launcher
|-- medical_advisor.py        # Tkinter GUI and application class
|-- medical_data.py           # Knowledge base and service/business logic
|-- tests/
|   |-- test_medical_data.py  # Unit tests for the service layer
|-- README.md
|-- .gitignore
```

## Requirements

- Python 3.8 or newer is recommended.
- Tkinter must be available in your Python installation.
- **No third-party Python packages are required.**
- There is no `requirements.txt` because the project uses Python's standard library only.

## How to Run

Open a terminal in the project folder and run either command:

```bash
python "medical advisor bot.py"
```

Or run the main module directly:

```bash
python medical_advisor.py
```

## Run the Tests

From the project root directory:

```bash
python -m unittest discover -s tests -v
```

The tests check the service layer without opening the Tkinter window.

## How the OOP Design Works

The application separates responsibilities into three main classes:

| Class | Responsibility |
|---|---|
| `MedicalKnowledgeBase` | Stores the static wellness tips, symptom categories, and self-care information. |
| `MedicalAdvisorService` | Validates input and provides data to the application. |
| `MedicalAdvisorApp` | Builds the Tkinter interface and responds to user actions. |

The GUI uses the service class rather than directly managing the knowledge-base dictionaries. This makes the code easier to understand, test, and maintain.

## Academic Purpose and Medical Disclaimer

This project is intended for learning Python programming and OOP concepts. It is **not** a clinically validated medical application. It does not diagnose conditions, prescribe medication, or replace professional medical advice.

If someone may be experiencing a medical emergency, they should contact local emergency services or seek urgent professional care. Do not rely on this application to assess an emergency.

## Possible Future Improvements

- Add a database to store application information.
- Add more unit tests and input scenarios.
- Improve the interface and accessibility.
- Add a formal model-view-controller structure as a later learning exercise.
