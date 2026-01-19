import requests
from typing import Optional

def check_website_connectivity(url: str) -> bool:
    """
    Test if a website is reachable.

    Args:
        url (str): The URL of the website to test.

    Returns:
        bool: True if the website is reachable, False otherwise.
    """

    try:
        # Attempt to send a GET request to the website
        response = requests.head(url)
        
        # If the request was successful, return True
        if response.status_code == 200:
            return True
        
        # Otherwise, return False
        else:
            return False
    
    except requests.RequestException as e:
        # Handle any exceptions that occur during the request
        print(f"An error occurred: {e}")
        return False


def main() -> None:
    """
    Main function for testing website connectivity.
    """

    # Example usage
    url = "https://www.example.com"
    
    if check_website_connectivity(url):
        print(f"{url} is reachable.")
    else:
        print(f"{url} is not reachable.")


if __name__ == "__main__":
    main()