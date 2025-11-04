# 🧠 Junior Jobs Scraper
#### 🎥 Video Demo: [Watch here](https://www.youtube.com/watch?v=osEOU7AOb4I)

---

### 📘 Description

**Junior Jobs Scraper** is a Python command-line tool that helps users quickly find **junior-level tech jobs** from [juniors.ro](https://juniors.ro).
It allows you to search for positions by **programming language**, **city**, and **experience level**, then collects and displays the results neatly in your terminal — or saves them into a **CSV file** for later use.

This project demonstrates hands-on experience with **web scraping**, **data parsing**, **error handling**, and **automation** in Python.

---

### ⚙️ Features

- 🔍 **Custom filters** — search by language, city, and experience level
- 🌐 **Web scraping** using `requests` and `BeautifulSoup`
- 🧾 **Structured data extraction** — title, company, location, date, technologies, and link
- 💾 **CSV export** — save your job results for later
- 🧪 **Automated testing** with `pytest` to ensure reliability

---

### 🧩 Project Structure

```text
project/
├── project.py           # Main Python script (core logic)
├── test_project.py      # Unit tests using pytest
├── requirements.txt     # Python dependencies
└── README.md            # Project documentation
```

### 🧠 How It Works

1. The user enters search filters such as programming language, city, and experience level.
2. The program builds a search query and fetches job results from **juniors.ro** using the **Requests** library.
3. The HTML response is parsed with **BeautifulSoup** to identify job listings.
4. The program extracts key details: job title, company, location, posting date, and application link.
5. The top 7 results are displayed in the terminal and saved into a **jobs.csv** file.

---

### 🧩 Main Functions Explained

| Function | Description |
|-----------|-------------|
| `format_filters()`       | Takes user input for filters (language, city, experience) and formats them into valid URL parameters for juniors.ro. This ensures the search URL works correctly even if the user leaves some fields blank. |
| `get_search_filters()`   | Handles user input in the terminal, ensuring that the provided data is valid and meaningful before continuing. |
| `fetch_page_content()`   | Sends an HTTP request to the generated search URL using the `requests` library. Returns the HTML page content if successful, or an error message if not.                                                    |
| `parse_jobs()`           | Parses the HTML response using `BeautifulSoup`. It finds all the sections of the page that represent job listings and returns them for further processing.                                                  |
| `extract_jobs_details()` | Loops through each job listing found in the parsed HTML and extracts its key details (title, company, location, posting date, technologies, and link). Handles missing data safely.                         |
| `display_jobs()`         | Prints the most relevant jobs (default: top 7) to the terminal with clean formatting and clear labels for each field. |
| `save_jobs_to_csv()`     | Saves all extracted job details to a CSV file named `jobs.csv`. This makes the data easy to store or analyze later. |
| `main()`                 | The “brain” of the application — it calls all other functions in order, from user input collection to final output. It controls the full workflow of the program.  |

---

### 🧪 Testing

The project includes automated tests written with **pytest** to validate functionality and handle edge cases.

These tests check:
- ✅ Filters are formatted correctly
- ✅ Job parsing returns the correct number of results
- ✅ Missing or incomplete job details are handled gracefully

### Run all tests with:
Make sure you have Python 3.8+ installed, then install dependencies with:
```bash
pip install -r requirements.txt
```
Then you can run the tests:
```bash
pytest test_project.py
```

### 🚀 How to Run
Run the main program using:
```bash
python project.py
```
Follow the on-screen prompts to enter filters and view or save job results.
Your job listings will also be saved to a file named jobs.csv in the same directory.
