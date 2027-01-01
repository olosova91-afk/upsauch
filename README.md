# Дубль · Калькулятор себестоимости нейросериала

[Открыть калькулятор](https://olosova91-afk.github.io/upsauch/)

Сколько стоит серия с учётом неудачных дублей и собственного времени? «Дубль» считает расходы, цену с выбранной наценкой и прибыль до налогов. Работает без регистрации и внешних сервисов.

## Why it matters

Creating AI-generated videos can be expensive, especially when scenes need multiple attempts. Dubl helps AI creators, freelancers, and small studios calculate their production costs and set fair prices for clients. It includes generation costs, extra attempts, additional expenses, and working hours.

I created this tool to simplify my own workflow and make it available to other creators. The project is free, open source, and works directly in a browser without registration. It is still in its early stages, and there is no reliable usage data yet.

## Первый расчёт

1. Скачайте index.html и откройте в браузере на компьютере. На телефоне удобнее открыть опубликованный сайт.
2. Нажмите «Загрузить пример». Пример заменяет текущие значения.
3. Подставьте число сцен, их среднюю длительность, расход кредитов в секунду и стоимость кредита в рублях. Дробные числа можно вводить через запятую.
4. Укажите общую длительность дополнительных дублей, прочие расходы, часы работы и ставку. Для всех дублей применяется один тариф.
5. Задайте наценку на себестоимость. Если клиент предложил свою цену, введите её для расчёта прибыли. Иначе используется цена с наценкой.
6. Нажмите «Скопировать расчёт». В текст попадут и внутренние расходы, и прибыль.

Последний расчёт сохраняется в браузере при доступном локальном хранилище. «Очистить поля» удаляет введённые значения.

## Пример на условных цифрах

Пять сцен по 24 секунды и ещё 20 секунд пересъёмок при расходе 2 кредита в секунду требуют 280 кредитов. По 1,50 ₽ за кредит это 420 ₽. Добавим 80 ₽ на звук и три часа работы по 1 000 ₽. Итого 3 500 ₽. При наценке 30% цена составит 4 550 ₽. Если клиент платит 5 000 ₽, прибыль до налогов равна 1 500 ₽.

## Для разработчиков

Весь интерфейс, стили и расчёты находятся в index.html. Сборка не требуется. Для проверки в Chromium запустите в папке проекта следующие команды.

```sh
python -m pip install playwright
python -m playwright install chromium
python test.py
```

Лицензия [MIT](LICENSE).
