# Игры разума (Python)

[![hexlet-check](https://github.com/TiltStable/python-project-49/actions/workflows/hexlet-check.yml/badge.svg)](https://github.com/TiltStable/python-project-49/actions)

Погрузитесь в экосистему Python и научитесь настраивать рабочее окружение. Подружитесь с менеджером зависимостей и линтером. Поймете, чем git отличается от GitHub, поработаете с внешними репозиториями. Получите опыт построения архитектуры полноценного приложения и написания чистого кода.

Учебный проект Хекслета: https://ru.hexlet.io/programs/python


## Стек

- Python 3.10+, [uv](https://docs.astral.sh/uv/) как менеджер пакетов
- [prompt](https://pypi.org/project/prompt/) для ввода пользователя
- pytest (тесты), ruff (линтер), Makefile (команды)

## Требования

- Python 3.10+
- [uv](https://docs.astral.sh/uv/getting-started/installation/)
- make (на Windows доступен через WSL; без make те же команды можно
  выполнить напрямую через uv — см. ниже)

## Установка

```bash
git clone https://github.com/TiltStable/python-project-49.git
cd python-project-49
make install
```

`make install` выполняет `uv sync`: создаёт виртуальное окружение и
устанавливает пакет вместе с зависимостями.

Чтобы команды `brain-games`, `brain-even`, `brain-calc`, `brain-gcd`,
`brain-progression`, `brain-prime` были доступны в терминале напрямую
(без `uv run`), соберите и установите пакет в систему:

```bash
make build
make package-install
```

`make package-install` выполняет `uv tool install dist/*.whl`.

Без make те же шаги выполняются напрямую:

```bash
uv sync
uv build
uv tool install dist/*.whl
```

## Использование

После установки пакета доступна команда приветствия:

```bash
brain-games
```

Первая игра — «Проверка на чётность». Пользователю показывается случайное
число; нужно ответить `yes`, если оно чётное, или `no`, если нечётное.
Три верных ответа подряд — победа, любой неверный или некорректный ввод
завершает игру.

```bash
brain-even
```

Пример игрового сеанса:

```text
Welcome to the Brain Games!
May I have your name? Sam
Hello, Sam!
Answer "yes" if the number is even, otherwise answer "no".
Question: 15
Your answer: no
Correct!
Question: 6
Your answer: yes
Correct!
Question: 7
Your answer: no
Correct!
Congratulations, Sam!
```

Игра «Калькулятор». Пользователю показывается случайное выражение из
чисел 1-100 со случайной операцией `+`, `-` или `*`; нужно вычислить
результат. Три верных ответа подряд — победа.

```bash
brain-calc
```

Пример игрового сеанса:

```text
Welcome to the Brain Games!
May I have your name? Sam
Hello, Sam!
What is the result of the expression?
Question: 4 + 10
Your answer: 14
Correct!
Question: 25 - 11
Your answer: 14
Correct!
Question: 25 * 7
Your answer: 175
Correct!
Congratulations, Sam!
```

Игра «НОД» (наибольший общий делитель). Пользователю показываются два
случайных числа; нужно ввести их наибольший общий делитель. Три верных
ответа подряд — победа.

```bash
brain-gcd
```

Пример игрового сеанса:

```text
Welcome to the Brain Games!
May I have your name? Sam
Hello, Sam!
Find the greatest common divisor of given numbers.
Question: 25 50
Your answer: 25
Correct!
Question: 100 52
Your answer: 4
Correct!
Question: 3 9
Your answer: 3
Correct!
Congratulations, Sam!
```

Игра «Арифметическая прогрессия». Пользователю показывается ряд из
10 чисел с заменённым на `..` случайным элементом; нужно назвать
пропущенное число. Три верных ответа подряд — победа.

```bash
brain-progression
```

Пример игрового сеанса:

```text
Welcome to the Brain Games!
May I have your name? Sam
Hello, Sam!
What number is missing in the progression?
Question: 5 7 9 11 13 .. 17 19 21 23
Your answer: 15
Correct!
Question: 2 5 8 .. 14 17 20 23 26 29
Your answer: 11
Correct!
Question: 14 19 24 29 34 39 44 49 54 ..
Your answer: 59
Correct!
Congratulations, Sam!
```

Игра «Простое ли число?». Пользователю показывается случайное число;
нужно ответить `yes`, если оно простое, или `no`, если нет. Три верных
ответа подряд — победа.

```bash
brain-prime
```

Пример игрового сеанса:

```text
Welcome to the Brain Games!
May I have your name? Sam
Hello, Sam!
Answer "yes" if given number is prime. Otherwise answer "no".
Question: 7
Your answer: yes
Correct!
Question: 49
Your answer: no
Correct!
Question: 97
Your answer: yes
Correct!
Congratulations, Sam!
```

---

<details>
<summary>Автоматические тесты Хекслета</summary>

Тесты запускаются на каждый коммит. За запуск отвечает файл `.github/workflows/hexlet-check.yml` — не удаляйте и не переименовывайте ни его, ни репозиторий.

</details>

## О Хекслете

[Хекслет](https://ru.hexlet.io/) — школа программирования: авторские программы обучения с практикой, поддержкой наставников и реальными проектами, которые остаются в резюме. Этот репозиторий — один из таких проектов.
