# Gemini LangGraph FastAPI Backend

A FastAPI backend application that integrates LangGraph with Google Gemini AI for intelligent email generation and chat functionality. This project demonstrates how to use LangGraph for workflow orchestration within a FastAPI backend.

## Features

- 🤖 **AI-Powered Email Generation**: Generate emails using Google Gemini AI with customizable tone, language, and context
- 🔄 **LangGraph Integration**: Leverage LangGraph for state management and workflow orchestration
- 💬 **Chat Functionality**: Chat endpoint for conversational interactions (in development)
- 🚀 **FastAPI Backend**: Modern, fast, and async-ready API framework
- 📦 **Modular Architecture**: Clean separation of concerns with routers, controllers, and models

## Tech Stack

- **FastAPI**: Modern web framework for building APIs
- **LangGraph**: Library for building stateful, multi-actor applications with LLMs
- **Google Gemini AI**: Google's generative AI model (gemini-2.0-flash, gemini-2.5-pro)
- **LangChain**: Framework for developing applications powered by language models
- **Uvicorn**: ASGI server for running FastAPI applications
- **Pydantic**: Data validation using Python type annotations

## Project Structure

```
gemini-langgraph-fastapi/
├── app/
│   ├── chat/
│   │   ├── controller.py    # Chat logic and LangGraph nodes
│   │   ├── model.py          # Chat data models
│   │   └── router.py         # Chat API routes
│   ├── email/
│   │   ├── controller.py     # Email generation logic
│   │   ├── model.py          # Email request/response models
│   │   └── router.py         # Email API routes
│   ├── graph.py              # LangGraph workflow definitions
│   └── router.py             # Main API router
├── main.py                   # FastAPI application entry point
├── requirements.txt          # Python dependencies
└── README.md                 # Project documentation
```

## Installation

1. **Clone the repository** (if applicable) or navigate to the project directory

### Option 1: Using pip and python

2. **Create a virtual environment** (recommended):

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Option 2: Using

2. **Install `uv`** (if not already installed):

   ```bash
   # On macOS and Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # On Windows
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

   # Or using pip
   pip install uv
   ```

3. **Install dependencies using `uv`**:
   ```bash
   uv pip install -r requirements.txt
   ```

## Environment Setup

1. **Create a `.env` file** in the root directory:

   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   ```

2. **Get your Gemini API Key**:
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key
   - Add it to your `.env` file

## Running the Application

### Option 1: Using Uvicorn directly

```bash
uvicorn main:app --reload
```

### Option 2: Running main.py

```bash
python main.py
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Root

- **GET** `/` - Health check endpoint
  ```json
  {
    "message": "Hello, Gemini LangGraph FastAPI Backend is live!"
  }
  ```

### Email Generation

- **GET** `/email/` - Welcome message
- **POST** `/api/generate_email` - Generate an email using LangGraph and Gemini AI

  **Request Body:**

  ```json
  {
    "tone": "professional",
    "ai_model": "gemini",
    "language": "English",
    "context": "Write a follow-up email after a job interview"
  }
  ```

  **Response:**

  ```json
  {
    "email": {
      "subject": "Thank you for the interview opportunity",
      "body": "Dear [Name],\n\nThank you for taking the time..."
    }
  }
  ```

### Chat

- **GET** `/chat/` - Welcome message for chat functionality

## API Documentation

Once the server is running, you can access:

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## How It Works

1. **Email Generation Flow**:

   - Client sends a POST request to `/api/generate_email` with tone, language, context, and AI model
   - The request is routed through the FastAPI router to the graph generator
   - LangGraph creates a state graph with an email generation node
   - The node calls the Gemini AI model to generate the email
   - The response is returned to the client

2. **LangGraph Integration**:
   - LangGraph is used to manage the workflow state
   - Each workflow step is defined as a node in the graph
   - The graph is compiled and executed when invoked

## Development

### Adding New Features

1. Create a new module in the `app/` directory (e.g., `app/new_feature/`)
2. Add `controller.py`, `model.py`, and `router.py` files
3. Include the router in `main.py`:
   ```python
   from app.new_feature.router import router as new_feature_router
   app.include_router(new_feature_router, prefix="/new_feature")
   ```

## Dependencies

See `requirements.txt` for the complete list of dependencies:

- fastapi
- uvicorn
- pydantic
- python-dotenv
- google-generativeai
- langgraph
- langchain
- langchain-google-genai

## Reference

This project is based on the tutorial: [How to Use LangGraph Within a FastAPI Backend](https://dev.to/anuragkanojiya/how-to-use-langgraph-within-a-fastapi-backend-amm)

## License

This project is open source and available for educational purposes.

## Contributing

Contributions, issues, and feature requests are welcome!
