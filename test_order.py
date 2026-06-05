import sender_stand_request
import data
# Автотест: Создание и получение заказа
def test_create_and_fetch_order():
    # Создание нового заказа
    create_response = sender_stand_request.create_order(data.order_body)

    if create_response.status_code == 201:
        tracker_id = create_response.json().get("track")
    else:
        return

    # Получение информации о заказе по трекеру
    fetch_response = sender_stand_request.fetch_order_by_tracker(tracker_id)

    assert fetch_response.ok, f"Ошибка при получении данных заказа: {fetch_response.status_code}"

# Проверка статус-кода
    if fetch_response.status_code != 200:
        raise Exception(f"Ошибка: получен статус-код {fetch_response.status_code}")

    order_details = fetch_response.json()