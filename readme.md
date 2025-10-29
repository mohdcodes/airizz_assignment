# AiRizz Assignment – Option 1: AI Claims Validation Assistant

## Overview
This project is my submission for the AiRizz AI/ML Engineer Case Study (Option 1).  
The goal is to build an AI assistant that validates healthcare claim data by identifying missing or inconsistent information and generating a structured summary with a confidence score.

The solution uses Python for local validation and Google's Gemini API for reasoning and report generation.

## Features
- Checks for missing or empty claim fields.
- Detects inconsistent or invalid data (e.g., future treatment dates).
- Uses Gemini to analyze the claim and produce a JSON summary.
- Generates a confidence score for claim completeness.
- Outputs results in a structured, machine-readable JSON format.

## Project Structure
airizz_assignment/

├── main.py

├── prompts.py

├── utils.py

├── sample_input.json

├── sample_output.json

├── requirements.txt

├── README.md

└── documentation.md



## Setup Instructions
1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
Add your Gemini API key in a .env file:


GEMINI_API_KEY=your_api_key_here
Run the script:

TO RUN THE SCRIPT:- 
python main.py


NOTE:-
The output will be saved in sample_output.json.




Example Input

{
  "claim_id": "CLM-001",
  
  "patient_name": "John Doe",
  
  "patient_id": "P12345",
  
  "diagnosis": "",
  
  "treatment_date": "2025-10-12",
  
  "claim_amount": 15000,
  
  "insurance_id": "INS9087",
  
  "doctor_name": "Dr. Raj Verma",
  
  "hospital_name": "City Care Hospital"
}





Example Output

{
  "missing_fields": ["diagnosis"],
  
  "inconsistencies": [],
  
  "confidence_score": 60,
  
  "summary": "The claim is missing the 'diagnosis' field. Other fields appear complete and valid. Confidence score is 60."

}