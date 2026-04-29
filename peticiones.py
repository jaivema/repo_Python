"""Requests is an HTTP library, written in Python, for human beings."""
import requests


def print_user(user_data):
    """Print user information including username, email, ID, and name."""
    print("Username:", user_data["username"], "Email:", user_data["email"])
    print(f'\n Identificator: {user_data["id"]}\n Usuario: {user_data["name"]}')
    print("\n")


URL = "https://jsonplaceholder.typicode.com/users/2"
response = requests.get(URL, timeout=5)

if response.status_code == 200:
    print("## Respuesta correcta")

    usuario = response.json()
    print(usuario)
    print_user(usuario)

else:
    print(f"Error: {response.status_code}")
