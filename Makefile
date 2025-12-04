# -----------------------------------------
#  Multi-RAG Project Makefile Sridhar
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

# Run FastAPI app
run:
	@if [ ! -d "$(VENV)" ]; then echo "❌ Virtual env not found! Run 'make env' first."; exit 1; fi
	@echo "➡ Killing any process on port 8501..."
	@lsof -ti:8501 | xargs kill -9 2>/dev/null || true
	@echo "➡ Starting FastAPI server..."
	. $(VENV)/bin/activate && uvicorn app:app --reload --port 8501

# Code formatting
format:
	@if [ ! -d "$(VENV)" ]; then echo "❌ Virtual env not found! Run 'make env' first."; exit 1; fi
	. $(VENV)/bin/activate && black .

# Linting
lint:
	@if [ ! -d "$(VENV)" ]; then echo "❌ Virtual env not found! Run 'make env' first."; exit 1; fi
	. $(VENV)/bin/activate && flake8 .

# Remove virtual environment (does not affect index or data)
clean:
	@echo "➡ Removing virtual environment..."
	rm -rf $(VENV)
	@echo "✔ Removed virtual environment."

# Full reset (rebuilds env and dependencies, does not delete index/data)
reset: clean env install
	@echo "✔ Environment reset complete."

# Help
help:
	@echo "Available commands:"
	@echo "  make env            - Setup virtual environment"
	@echo "  make build-index    - Build FAISS index. Run only first time or if data changed"
	@echo "  make install        - Install dependencies"
	@echo "  make run            - Run FastAPI app"
	@echo "  make format         - Format code"
	@echo "  make lint           - Lint code"
	@echo "  make clean          - Remove virtual environment"
	@echo "  make reset          - Reset environment"
	@echo "  make help           - Show this help"
