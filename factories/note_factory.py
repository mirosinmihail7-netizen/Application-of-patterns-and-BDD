from uuid import uuid4


class NoteFactory:
    @staticmethod
    def valid_note():
        suffix = uuid4().hex[:8]
        return {
            "title": f"Тестовая заметка {suffix}",
            "content": f"Тестовое содержимое {suffix}",
        }

    @staticmethod
    def invalid_note():
        return {
            "title": "",
            "content": "",
        }

    @staticmethod
    def updated_note():
        suffix = uuid4().hex[:8]
        return {
            "title": f"Обновлённая заметка {suffix}",
            "content": f"Обновлённое содержимое {suffix}",
        }
