from pages.notes_api import NotesApi


def before_scenario(context, scenario):
    context.api = NotesApi("http://127.0.0.1:8000")
    context.note_payload = None
    context.updated_payload = None
    context.note_id = None
    context.response = None

    if "empty_notes" in scenario.tags:
        response = context.api.reset_test_data()
        assert response.status_code == 200, (
            f"Не удалось очистить тестовые данные: "
            f"{response.status_code}, {response.text}"
        )

