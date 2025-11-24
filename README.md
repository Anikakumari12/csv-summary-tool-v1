# CSV Summary Tool

A **command-line Python tool** to quickly analyze and summarize CSV files.  
This tool is ideal for data engineers, analysts, and anyone working with datasets.


## Features

- Prints a clean summary of any CSV file
- Shows number of rows and columns
- Lists column names and data types
- Detects missing values per column
- Displays basic statistics (numeric and text columns)
- Saves summary to a text file (`summary_output.txt`)
- Easy-to-use CLI command for quick execution


## Demo CSV

Sample CSV used for testing:

```csv
name,age,city,salary
Anika,25,Pune,50000
Rahul,30,Delhi,60000
Priya,28,Mumbai,
Amit,,Bangalore,45000


## Installation

1.Clone the repository:
git clone https://github.com/<your-username>/csv-summary-tool.git
cd csv-summary-tool

2.Create and activate a virtual environment:
python3 -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows

3.Install the tool locally:
pip install -e .

##Usage

Run using Python:
python summarize_csv.py demo.csv

Run as a CLI command:
summarize demo.csv

Output:
Summary displayed in terminal
Summary saved to summary_output.txt

##Project Structure
csv_summary/
│
├── summarize_csv.py      # Main script
├── setup.py              # CLI setup
├── demo.csv              # Sample CSV file
├── summary_output.txt    # Generated summary
├── README.md
└── .gitignore


##Requirements
Python 3.x
Pandas library (pip install pandas)

##Future Improvements
Option to save output in CSV or JSON format
Enhanced formatting and color in terminal output
Support for large CSV files with progress bar
GUI version using Streamlit or Tkinter


Author
Anika Kumari – Data Engineer 👷‍♀️

LinkedIn: [https://www.linkedin.com/in/anika-kumari-data-engineer/]

GitHub: [https://github.com/Anikakumari12]