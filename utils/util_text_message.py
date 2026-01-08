import json

PATH_FILE_TEXT_MESSAGE_PATHS = "utils/text_message_paths.json"
START_PATH_TEXT_MESSAGE_FILES = "text_messages/"

def get_text_message(code: str) -> str:
    with open(PATH_FILE_TEXT_MESSAGE_PATHS, 'r', encoding='utf-8') as file:
        json_data = json.load(file)
    path_file_text_message = json_data[code]

    with open(START_PATH_TEXT_MESSAGE_FILES + path_file_text_message, 'r', encoding='utf-8') as file:
        text_message = file.read()

    return text_message