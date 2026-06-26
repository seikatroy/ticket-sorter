# Ticket Sorter API

A Flask-based API that classifies customer support tickets.

## Features

* Wrong Transfer Detection
* Payment Failed Detection
* Refund Request Detection
* Phishing Detection
* Severity Classification
* Department Routing
* Human Review Flagging

## Endpoints

### GET /health

Returns API health status.

### POST /sort-ticket

Accepts a customer ticket and returns:

* case_type
* severity
* department
* agent_summary
* human_review_required
* confidence

## Local Run

pip install -r requirements.txt

python app.py

## Deployment

Hosted on Render.

Live URL:

https://ticket-sorter-5lm0.onrender.com

## Author

Saikat Roy
