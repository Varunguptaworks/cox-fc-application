COX FAN FORM — QUICK START

This is a small Flask website. Every valid form submission is appended to:
cox_fan_submissions.xlsx

RUN ON WINDOWS
1. Install Python 3 if it is not already installed.
2. Extract this ZIP file.
3. Open Command Prompt in the extracted cox_fan_form folder.
4. Run:
   py -m pip install -r requirements.txt
5. Then run:
   py app.py
6. Open this address in your browser:
   http://127.0.0.1:5000

EXCEL DATA
- The Excel file is created automatically after the first submission.
- It will appear in the same folder as app.py.
- Close the Excel workbook before submitting again if Excel has locked the file.

IMPORTANT
- This version is intended for local testing on your own computer.
- To collect responses from other people over the internet, the app must be deployed to a hosting service. The Excel file must then be stored on that server (or replaced with a shared database/cloud spreadsheet).
- Do not publish this as-is for sensitive personal information. Add suitable privacy/security measures before public deployment.
- The account link is optional; the other fields marked with * are required.
