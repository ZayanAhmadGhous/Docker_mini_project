# Docker_mini_project

# Salary Prediction API (FastAPI + Docker)

This project is a simple end-to-end Machine Learning API that predicts salary based on:

* Age
* Working Hours
* Experience

## Tech Stack

* Python
* Scikit-learn
* FastAPI
* Docker

## Features

* Trained ML model for salary prediction
* REST API for inference
* Dockerized application for portability

## Run Locally

### Without Docker

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### With Docker

```bash
docker build -t salary-api .
docker run -p 8000:8000 salary-api
```

## API Endpoint

POST `/predict`

Input:

```json
{
  "age": 25,
  "hours": 8,
  "exp": 2
}
```

Output:

```json
{
  "status": "success",
  "prediction": 50000
}
```

## Future Improvements

* Deploy on cloud (AWS/GCP)
* Add model monitoring
* Improve model performance

