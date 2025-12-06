# -----------------------------------------
#  Multi-RAG Project Makefile
# -----------------------------------------

# Python version that supports torch + transformers
PYTHON_VERSION=3.10.12
VENV=venv

# -----------------------------------------
# Setup Environment
# -----------------------------------------

# Create virtual environment using pyenv Python
env:
	@echo "➡ Setting Python version to $(PYTHON_VERSION)"
	pyenv install -s $(PYTHON_VERSION)
	pyenv local $(PYTHON_VERSION)
	@echo "➡ Creating virtual environment..."
	pyenv exec python -m venv $(VENV)
	@echo "✔ Virtual environment created using Python $(PYTHON_VERSION)"
	@echo "Run: source venv/bin/activate"

# Build FAISS index (only first time or if data changed)
build-index:
	@if [ ! -d "$(VENV)" ]; then echo "❌ Virtual env not found! Run 'make env' first."; exit 1; fi
	@echo "➡ Building FAISS index..."
	. $(VENV)/bin/activate && python build_index.py
	@echo "✔ Index built and saved."

# Install dependencies
install:
	@if [ ! -d "$(VENV)" ]; then echo "❌ Virtual env not found! Run 'make env' first."; exit 1; fi
	@echo "➡ Upgrading pip..."
	. $(VENV)/bin/activate && pip install --upgrade pip
	@echo "➡ Installing requirements..."
	. $(VENV)/bin/activate && pip install -r requirements.txt
	@echo "✔ All requirements installed."

# Run FastAPI app (port 8051)
run:
	@if [ ! -d "$(VENV)" ]; then echo "❌ Virtual env not found! Run 'make env' first."; exit 1; fi
	@echo "➡ Killing any process on port 8051..."
	@lsof -ti:8051 | xargs kill -9 2>/dev/null || true
	@echo "➡ Starting FastAPI server..."
	. $(VENV)/bin/activate && uvicorn app:app --reload --port 8051

# Run FastAPI app (port 8000)
fastapi:
	@if [ ! -d "$(VENV)" ]; then echo "❌ Virtual env not found! Run 'make env' first."; exit 1; fi
	@echo "➡ Killing any process on port 8000..."
	@lsof -ti:8000 | xargs kill -9 2>/dev/null || true
	@echo "➡ Starting FastAPI server..."
	. $(VENV)/bin/activate && uvicorn app:app --reload --port 8000

# Run Streamlit app
# Run Streamlit app
streamlit:
	@if [ ! -d "$(VENV)" ]; then echo "❌ Virtual env not found! Run 'make env' first."; exit 1; fi
	@echo "➡ Starting Streamlit app..."
	. $(VENV)/bin/activate && streamlit run app.py


# Code formatting
format:
	@if [ ! -d "$(VENV)" ]; then echo "❌ Virtual env not found! Run 'make env' first."; exit 1; fi
	. $(VENV)/bin/activate && black .

# Linting
lint:
	@if [ ! -d "$(VENV)" ]; then echo "❌ Virtual env not found! Run 'make env' first."; exit 1; fi
	. $(VENV)/bin/activate && flake8 .

# Remove virtual environment
clean:
	@echo "➡ Removing virtual environment..."
	rm -rf $(VENV)
	@echo "✔ Removed virtual environment."

# Full reset
reset: clean env install build-index
	@echo "✔ Environment reset complete."

# Help
help:
	@echo "Available commands:"
	@echo "  make env            - Setup virtual environment"
	@echo "  make build-index    - Build FAISS index"
	@echo "  make install        - Install dependencies"
	@echo "  make run            - Run FastAPI app (port 8051)"
	@echo "  make fastapi        - Run FastAPI app (port 8000)"
	@echo "  make streamlit      - Run Streamlit app"
	@echo "  make format         - Format code"
	@echo "  make lint           - Lint code"
	@echo "  make clean          - Remove virtual environment"
	@echo "  make reset          - Reset environment"
	@echo "  make help           - Show this help"
