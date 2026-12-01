# Лабораторная работа 9 — CI и CD

Учебный REST API Flask: `GET /health` возвращает HTTP 200 и JSON
`{"status":"ok"}`. Деплой в облако и Docker являются необязательными
пунктами методички и в данный проект не включены.

## Локальный запуск

Требуется Python 3.12 или новее.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m flake8 app.py tests
.\.venv\Scripts\python.exe -m pytest -v --junitxml=reports/junit.xml
.\.venv\Scripts\python.exe app.py
```

Откройте http://127.0.0.1:5000/health после запуска сервера.

## Конвейер

`.github/workflows/ci-cd.yml` запускается при push в main, pull request
в main и вручную. Последовательность: checkout, Python 3.12, зависимости,
flake8, pytest, сохранение JUnit. После успешного push в main отдельная
задача формирует архив приложения. Это подготовка артефакта доставки;
автоматический деплой не настроен. Права токена ограничены чтением.

## Эксперимент с красным билдом

После первого успешного запуска в `tests/test_app.py` замените ожидаемый
код в `test_health_status` с `200` на `500`, сделайте commit и push в main.
Тест должен упасть, задача package не должна выполниться. Затем верните
`200`, сделайте commit и push и проверьте восстановление зелёного билда.
Сохраните реальные скриншоты страницы Actions и деталей двух запусков.

## Источники

- https://docs.github.com/en/actions/tutorials/build-and-test-code/python
- https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions
