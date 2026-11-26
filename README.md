****TechKraft AI Internship Assessment

**Project Overview:
This project is designated as a part of the TechKradt AI Internship ASSESSment. It covers the basic understanding python programming, data cleaning, text preprocessing, API integration, error handling and fundamentals concepts of prompt engineering, RAG and AI SAFety.

**
**Project Structure
techkraft-ai-assessment/
|
|- data/
   |-  cleaned_tickets.json
   |- support_tickets.json
|
|
|
|-task1_nlp_cleaner.py
|- task2 api_client.py
|- Answers.md
|- README.md
|- requirements.txt
|-.gitignore

**Requirements
- 3.14
- pip
- Internet/data connection for api requests

Installation and Setup
1. Create a virtual environme**nt
 python -m venv venv

2. Activate the virtual environment
   For Windows CMD/Powershell:
   venv\Scripts\activate.bat
**
3. Install the required packages
   python -m pip intall -r requirements.txt

How to Run the Project

Task 1: Data Cleaning and Basic NLP
Run the following command:

**python task1_nlp_cleaner.py

This script performs the following operations:

Run the following command:

python task1_nlp_cleaner.py

This script performs the following operations:

Removes duplicate support tickets.

Handles missing and empty queries.

Cleans unnecessary whitespace and HTML tags.**

Converts text to lowercase.

Removes punctuation and stop words.

Counts ticket categories and identifies the top five keywords.

Saves the processed data in data/cleaned_tickets.jsoRun the following command:

python task1_nlp_cleaner.py

This script performs the following operations:

-Sends a GET request to the JSONPlaceholder API.

-Retrieves the first five posts.

-Extracts the post ID, title, and content.

-Calculates the word count for each post.

-Handles timeout, connection, and HTTP errors.

-Returns fallback documents when the API request fails.

Task 3: Prompt Engineering, RAG and AI Safety


-HR FAQ prompt design and controlling hallucinations.

-Document chunking and overlap in RAG.

-Prompt injection and practical security measures.

Dependencies

The project uses:

-requests – for making HTTP requests.

-json, re, logging, and collections – Python standard library modules.

****
