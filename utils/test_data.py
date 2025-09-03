import json
import os


class TestData:
    _data = None

    @classmethod
    def _load_data(cls):
        if cls._data is None:
            data_file_path = os.path.join(os.path.dirname(__file__), 'test_data.json')
            with open(data_file_path, 'r', encoding='utf-8') as file:
                cls._data = json.load(file)
        return cls._data

    @classmethod
    def get_login_data(cls, user_type):
        data = cls._load_data()
        return data.get('login_users', {}).get(user_type, {})

    @classmethod
    def get_test_data(cls, section, key):
        data = cls._load_data()
        return data.get(section, {}).get(key)