import requests

NUMBER_OF_QUESTIONS = 10
CATEGORY = 1

parameters = {
    "amount": NUMBER_OF_QUESTIONS,
    "type": "boolean",
}

question_data = requests.get("https://opentdb.com/api.php", params=parameters)
question_data.raise_for_status()
question_data = question_data.json()

question_data = question_data["results"]