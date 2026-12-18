import requests


class NotesApi:

    def __init__(self, base_url):
        self.base_url = base_url.rstrip("/")
        self.notes_url = f"{self.base_url}/notes"
        self.session = requests.Session()

    def create_note(self, payload):
        return self.session.post(
            self.notes_url,
            json=payload,
            timeout=10,
        )

    def get_all_notes(self):
        return self.session.get(
            self.notes_url,
            timeout=10,
        )

    def get_note(self, note_id):
        return self.session.get(
            f"{self.notes_url}/{note_id}",
            timeout=10,
        )

    def update_note(self, note_id, payload):
        return self.session.put(
            f"{self.notes_url}/{note_id}",
            json=payload,
            timeout=10,
        )

    def delete_note(self, note_id):
        return self.session.delete(
            f"{self.notes_url}/{note_id}",
            timeout=10,
        )

    def reset_test_data(self):
        return self.session.delete(
            f"{self.base_url}/test/reset",
            timeout=10,
        )