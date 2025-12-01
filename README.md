# Async ML Prediction API 🏠

A high-performance Machine Learning API built with **FastAPI** and **Scikit-Learn**. This project demonstrates a production-ready architecture using asynchronous database logging, input validation, and automated testing.

## 🚀 Key Features

* **Real-time Prediction:** Serves Random Forest predictions via REST API.
* **Asynchronous Logging:** Uses `asyncio` and `BackgroundTasks` to log requests to SQLite without blocking the main thread.
* **Robust Pipelines:** ML preprocessing (Scaling/Encoding) is baked into the model artifact using Scikit-Learn Pipelines.
* **Validation:** Strict type checking using Pydantic models.
* **Testing:** Full integration testing suite using `pytest` and `httpx`.

## 🛠️ Tech Stack

* **Python 3.9+**
* **API:** FastAPI, Uvicorn
* **ML:** Scikit-Learn, Pandas, NumPy
* **Database:** SQLite (via SQLAlchemy Async & aiosqlite)
* **Testing:** Pytest, Pytest-Asyncio

## 📦 Installation & Setup

1. **Clone the repository**

    ```bash
    git clone [https://github.com/YOUR_USERNAME/async-ml-service.git](https://github.com/YOUR_USERNAME/async-ml-service.git)
    cd async-ml-service
    ```

2. **Install Dependencies**

    ```bash
    pip install -r requirements.txt
    ```

3. **Train the Model**
    Before running the API, generate the model pipeline artifact:

    ```bash
    python train_model.py
    ```

    *This creates `house_price_model.pkl`.*

4. **Run the Server**

    ```bash
    uvicorn main:app --reload
    ```

    Access the auto-documentation at: `http://127.0.0.1:8000/docs`

## 🧪 Running Tests

This project uses `pytest` with asynchronous support. The tests simulate the API lifespan to ensure the model loads correctly.

```bash
pytest -v
