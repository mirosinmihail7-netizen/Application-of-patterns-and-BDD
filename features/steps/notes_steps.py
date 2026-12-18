from behave import given, when, then

from factories.note_factory import NoteFactory


def response_json(context):
    try:
        return context.response.json()
    except ValueError:
        return None


def extract_note_id(data):
    if not isinstance(data, dict):
        return None

    if "id" in data:
        return data["id"]

    if isinstance(data.get("note"), dict):
        return data["note"].get("id")

    return None


@given("подготовлены валидные данные заметки")
def step_valid_payload(context):
    context.note_payload = NoteFactory.valid_note()


@given("подготовлены некорректные данные заметки")
def step_invalid_payload(context):
    context.note_payload = NoteFactory.invalid_note()


@given("создана заметка")
def step_create_note(context):
    context.note_payload = NoteFactory.valid_note()
    response = context.api.create_note(context.note_payload)

    # Этот статус должен соответствовать документации API.
    assert response.status_code in (200, 201), (
        f"Не удалось создать заметку: "
        f"{response.status_code}, {response.text}"
    )

    context.note_id = extract_note_id(response.json())
    assert context.note_id is not None, (
        f"В ответе создания не найден id: {response.text}"
    )


@given("список заметок очищен")
def step_empty_list(context):
    # Здесь нужна реальная подготовка окружения.
    # Не подменяйте её простым ожиданием, что база случайно пуста.
    context.expected_empty_list = True


@given("выбран несуществующий id заметки")
def step_missing_id(context):
    # Уточните тип id и формат URL по API.
    context.note_id = 999999


@given("подготовлены новые данные заметки")
def step_updated_payload(context):
    context.updated_payload = NoteFactory.updated_note()


@when("я отправляю запрос на создание заметки")
def step_send_create(context):
    context.response = context.api.create_note(context.note_payload)


@when("я запрашиваю все заметки")
def step_get_all(context):
    context.response = context.api.get_all_notes()


@when("я запрашиваю заметку по её id")
def step_get_one(context):
    context.response = context.api.get_note(context.note_id)


@when("я изменяю заметку по её id")
def step_update(context):
    context.response = context.api.update_note(
        context.note_id,
        context.updated_payload,
    )


@when("я удаляю заметку по её id")
def step_delete(context):
    context.response = context.api.delete_note(context.note_id)


@then("код ответа равен {expected_status:d}")
def step_check_status(context, expected_status):
    assert context.response.status_code == expected_status, (
        f"Ожидался статус {expected_status}, "
        f"получен {context.response.status_code}; "
        f"тело ответа: {context.response.text}"
    )


@then("ответ содержит созданную заметку")
def step_check_created_note(context):
    data = response_json(context)
    assert data is not None, f"Ответ не является JSON: {context.response.text}"

    actual = data.get("note", data) if isinstance(data, dict) else data
    assert actual.get("title") == context.note_payload["title"], data
    assert actual.get("content") == context.note_payload["content"], data


@then("список заметок пуст")
def step_check_empty_list(context):
    data = response_json(context)
    assert data is not None, f"Ответ не является JSON: {context.response.text}"

    notes = data.get("notes", data) if isinstance(data, dict) else data
    assert isinstance(notes, list), f"Ожидался список, получено: {data}"
    assert notes == [], f"Ожидался пустой список, получено: {notes}"


@then("список содержит созданную заметку")
def step_check_list_contains_note(context):
    data = response_json(context)
    assert data is not None, f"Ответ не является JSON: {context.response.text}"

    notes = data.get("notes", data) if isinstance(data, dict) else data
    assert isinstance(notes, list), f"Ожидался список, получено: {data}"

    found = any(
        isinstance(note, dict)
        and note.get("id") == context.note_id
        for note in notes
    )
    assert found, f"Заметка с id {context.note_id} не найдена: {notes}"


@then("ответ содержит обновлённую заметку")
def step_check_updated_note(context):
    data = response_json(context)
    assert data is not None, f"Ответ не является JSON: {context.response.text}"

    actual = data.get("note", data) if isinstance(data, dict) else data
    assert actual.get("title") == context.updated_payload["title"], data
    assert actual.get("content") == context.updated_payload["content"], data


@then("заметка больше не находится по своему id")
def step_check_deleted_note(context):
    response = context.api.get_note(context.note_id)

    # Ожидается 404, если API после удаления отвечает Not Found.
    assert response.status_code == 404, (
        f"После удаления ожидался 404, получен "
        f"{response.status_code}: {response.text}"
    )

