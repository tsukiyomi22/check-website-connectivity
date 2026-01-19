**Check Website Connectivity**
=====================================

A simple Python script to test website connectivity.

**Description:**
This project provides a command-line tool to check if a given website is reachable from the user's machine.

**Features:**

* Tests website connectivity using HTTP requests
* Supports multiple protocols (HTTP, HTTPS)
* Displays the website's response status code and content

**Installation:**

```bash
pip install -r requirements.txt
```

**Usage Examples:**

```python
# Test a specific website
check_website "https://www.example.com"

# Set timeout for the test (optional)
check_website("https://www.example.com", timeout=5)

# Add multiple websites to test at once
websites = ["http://www.google.com", "https://www.github.com"]
for website in websites:
    check_website(website, timeout=3)
```

**Usage Notes:**

* Make sure to replace the `requirements.txt` file with your project's dependencies.
* Use caution when testing sensitive or private networks.

**Author:** Yorsh

**License:** MIT License