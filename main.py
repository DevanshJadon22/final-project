# main.py
# To run this application:
# 1. Make sure you have Python installed.
# 2. Install the required libraries:
#    pip install fastapi "uvicorn[standard]"
# 3. Save this code as 'main.py'.
# 4. Run the application from your terminal:
#    uvicorn main:app --host 0.0.0.0 --port 8000

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Any
import datetime

# Initialize the FastAPI application
app = FastAPI(
    title="Bajaj Finserv Health Backend Hiring Challenge API",
    description="An API to process an array of data and return structured information.",
    version="1.0.0",
)

# --- Pydantic Models ---
# This model defines the structure of the incoming request body.
# It expects a single key "data" which is a list of strings.
class RequestData(BaseModel):
    data: List[str] = Field(..., example=["a", "1", "334", "4", "R", "$"])

# This model defines the structure of the successful response.
class ResponseData(BaseModel):
    is_success: bool
    user_id: str
    email: str
    roll_number: str
    odd_numbers: List[str]
    even_numbers: List[str]
    alphabets: List[str]
    special_characters: List[str]
    sum: str
    concat_string: str


# --- API Endpoint ---
@app.post("/bfhl", response_model=ResponseData, status_code=status.HTTP_200_OK)
async def process_data(request: RequestData):
    """
    This endpoint processes an array of strings and returns a structured JSON response.
    It separates numbers, alphabets, and special characters, performs calculations,
    and formats the output as per the requirements.
    """
    try:
        # --- Personal Information ---
        # These values are hardcoded as per the example.
        full_name = "saurabh_kumar"
        dob_ddmmyyyy = "25092002"
        user_id = f"{full_name}_{dob_ddmmyyyy}"
        email = "sk7238@srmist.edu.in"
        roll_number = "RA2011003010243"

        # --- Data Processing Logic ---
        input_data = request.data
        
        odd_numbers = []
        even_numbers = []
        alphabets = []
        special_characters = []
        total_sum = 0
        alpha_string = ""

        # Iterate through each item in the input data array
        for item in input_data:
            # Check if the item is a number
            if item.replace('.', '', 1).isdigit() or (item.startswith('-') and item[1:].replace('.', '', 1).isdigit()):
                num = int(float(item)) # Convert to float first to handle decimals, then to int
                total_sum += num
                if num % 2 == 0:
                    even_numbers.append(str(item))
                else:
                    odd_numbers.append(str(item))
            # Check if the item is an alphabet
            elif item.isalpha():
                alphabets.append(item.upper())
                alpha_string += item
            # Otherwise, it's a special character
            else:
                special_characters.append(item)

        # --- String Concatenation and Formatting ---
        # Reverse the collected alphabetical string
        reversed_alpha_string = alpha_string[::-1]
        concat_string = ""
        # Apply alternating caps
        for i, char in enumerate(reversed_alpha_string):
            if i % 2 == 0:
                concat_string += char.lower()
            else:
                concat_string += char.upper()

        # --- Construct the Response ---
        response = {
            "is_success": True,
            "user_id": user_id,
            "email": email,
            "roll_number": roll_number,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(total_sum),
            "concat_string": concat_string,
        }
        return response

    except Exception as e:
        # Gracefully handle any unexpected errors during processing
        # Log the error for debugging purposes (in a real app)
        print(f"An error occurred: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail={
                "is_success": False,
                "user_id": "saurabh_kumar_25092002", # Provide user_id even in failure
                "error_message": "An internal server error occurred.",
            },
        )

# --- Root Endpoint for Health Check ---
@app.get("/", summary="Health Check")
async def read_root():
    """
    A simple health check endpoint to confirm the API is running.
    """
    return {"status": "API is running"}