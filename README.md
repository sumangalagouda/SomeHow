# FarmGuard Backend

This is the backend for the FarmGuard digital farm management platform, built using Flask.

## Project Structure

- `src/app.py`: Entry point of the Flask application. Initializes the app, sets up CORS, and registers the API and authentication routes.
- `src/api/`: Contains the API module.
  - `__init__.py`: Initializes the API module.
  - `endpoints.py`: Implements the RESTful API endpoints for user authentication, profile management, forum posts, health calendar tasks, market listings, file uploads, and AI integration.
- `src/auth/`: Contains the authentication module.
  - `__init__.py`: Initializes the authentication module.
  - `jwt.py`: Contains JWT authentication logic, including token creation and verification.
- `src/ai/`: Contains the AI module.
  - `__init__.py`: Initializes the AI module.
  - `flows.py`: Logic for interacting with Genkit AI flows, including disease prediction and health calendar generation.
- `src/models/`: Contains the models module.
  - `__init__.py`: Initializes the models module.
  - `schema.py`: Defines the database schema for the MySQL database.
- `src/config.py`: Configuration settings for the Flask application.
- `requirements.txt`: Lists the dependencies required for the project.
- `.env`: Contains environment variables for the application.

## Setup Instructions

1. Clone the repository:
   ```
   git clone <repository-url>
   cd farmguard-backend
   ```

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

4. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Set up the environment variables in the `.env` file.

6. Run the application:
   ```
   python src/app.py
   ```

## API Usage

Refer to the `src/api/endpoints.py` file for detailed information on the available API endpoints and their usage.

## Additional Information

For any issues or contributions, please refer to the project's GitHub page.