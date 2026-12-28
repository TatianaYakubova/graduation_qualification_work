# Проектная документация ИИ-агента (MVP)

## 1. ТЗ (MVP)
Цель: автоматизировать разбор вариативных бизнес-решений (Word/Excel/текст/письмо) в JSON-конверт операций.

Вход: файл или текст письма (обезличенный).
Выход: JSON-конверт (order, action, fields, confidence, warnings, source_refs).

Типы действий: create_tariff, change_tariff, cancel_tariff, prolong_tariff, create_segment, cancel_segment, include_client_in_segment, exclude_client_from_segment.

Обязательные поля: ИНН, пункт тарифного сборника, ставки, даты, условия взимания, примечания/признак наследования, идентификатор КС.

Критерии приёмки MVP:
- ≥ 90% обязательных полей верно на тестовой выборке;
- 0 критических ошибок (неверная ставка/ИНН);
- все спорные кейсы в эскалации;
- сквозной прогон «письмо → конверт → mock-бэк» работает.

## 2. Описание архитектуры (MVP)
Preprocessor → LLM Extractor (mock) → Tools (mock) → Validator → Envelope Builder → mock-бэк; при низком confidence — Escalation.

## 3. Модель данных (MVP)
JSON Schema конверта — см. docs/envelope_schema.json.

## 4. Прототип пайплайна
prototype/pipeline_mvp.py — скрипт: файл → текст → mock-LLM → tools → validator → конверт.


