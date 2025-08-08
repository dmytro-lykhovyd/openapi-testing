
## 🔧 План заняття на 1 годину: мок-сервер + OpenAPI + Schemathesis

---

### 🎯 Мета:

* створити мок-сервер за OpenAPI специфікацією
* написати `openapi.yaml`
* підняти сервер (наприклад, [Prism](https://github.com/stoplightio/prism), [Mockoon](https://mockoon.com/), або `openapi-backend`)
* запустити [Schemathesis](https://schemathesis.readthedocs.io/) — інструмент для контрактного тестування OpenAPI

---

### 1. ⚙️ Створення openapi.yaml (15 хв)

Мінімальна OpenAPI 3.0 специфікація:

```yaml
openapi: 3.0.0
info:
  title: User API
  version: 1.0.0

paths:
  /users:
    post:
      summary: Create user
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/User'
      responses:
        '201':
          description: Created
        '400':
          description: Invalid input

components:
  schemas:
    User:
      type: object
      required:
        - name
        - email
        - phone_number
      properties:
        name:
          type: string
        email:
          type: string
          format: email
        phone_number:
          type: string
```

Зберігаєш як `openapi.yaml`.

---

### 2. 🧪 Запуск мок-сервера (15 хв)

#### Варіант 1: **Prism** (рекомендується, якщо є Node.js)

```bash
npm install -g @stoplight/prism-cli
prism mock openapi.yaml
```

Сервер запуститься на `http://127.0.0.1:4010`

#### Варіант 2: **Mockoon**

* GUI-варіант, дуже зручний
* Скачуй з [https://mockoon.com/](https://mockoon.com/)
* Імпортуй OpenAPI-файл і запускай мок

---

### 3. 📦 Встановлення Schemathesis (5 хв)

```bash
pip install schemathesis
```

---

### 4. 🚀 Запуск контракт-тестів (10 хв)

```bash
schemathesis run http://127.0.0.1:4010/openapi.yaml
```

або

```bash
schemathesis run openapi.yaml --base-url=http://127.0.0.1:4010
```

> Schemathesis згенерує багато різних варіантів JSON payloads, включаючи невалідні, і перевірить, чи відповідає сервер OpenAPI-спеціфікації.

---

### 5. 🧠 Пояснення: Що таке контрактне тестування

**Контрактне тестування** — це перевірка того, що API реалізоване згідно зі специфікацією (наприклад, `openapi.yaml`). У контексті Schemathesis це виглядає так:

* Є OpenAPI-опис (контракт)
* Schemathesis бере цей контракт, генерує тести (у т.ч. edge cases)
* Проганяє їх по реальному (чи моковому) серверу
* Якщо API не поводиться відповідно до опису — тести падають

---

## 🧰 Альтернативи мок-серверів:

| Інструмент          | Особливості                              |
| ------------------- | ---------------------------------------- |
| **Prism**           | Мок + proxy, з OpenAPI підтримкою        |
| **Mockoon**         | GUI, можна запускати як десктоп/CLI      |
| **WireMock**        | Більш складний, але потужний, DSL + Java |
| **OpenAPI-backend** | Node.js, може як мок, так і роути API    |

---

## 💡 Ідеї на майбутнє:

* Зробити негативні тести через Schemathesis
* Параметризувати сценарії (наприклад, user з пустим email, довгим ім’ям тощо)
* Підключити це до CI (наприклад, GitHub Actions)

---

🔔 **Готовий починати?** Напиши, який варіант мок-сервера обираєш: `Prism`, `Mockoon`, `openapi-backend`, чи хочеш щоб я допоміг з одним з них.


### 🔹 Відповідь коротко:

> **Краще створити новий проєкт (і новий репозиторій).**
> Це буде чистіше, гнучкіше і зручніше для CI, масштабування та для відділення responsibilities (мок — окремо, API-тести — окремо).

---

### 🔹 Чому краще окремий проєкт:

| Причина                                         | Пояснення                                                                     |
| ----------------------------------------------- | ----------------------------------------------------------------------------- |
| 🔸 Розділення відповідальностей                 | Один проєкт — це тестування реального API. Інший — для моканого API та спеки. |
| 🔸 Легше CI/CD                                  | Тест-раннери, запуск мок-сервера, перевірки — це окремі пайплайни.            |
| 🔸 Можливість перетестити чужий OpenAPI         | Ти можеш додати чужу `.yaml` і проганяти контрактні тести.                    |
| 🔸 Не плутаються фікстури, дата-генератори тощо | В мок-серверному проєкті — фокус на специфікації і контрактах.                |

---

### 🔹 Структура нового проєкту

```bash
mock-api-contract-tests/
├── openapi.yaml              # <-- твоя OpenAPI спека
├── mock_server.py            # <-- FastAPI або Flask мок-сервер
├── requirements.txt
├── tests/
│   └── test_contract.py      # <-- schemathesis-based tests
└── README.md
```

---

### 🔹 Мінімальні кроки:

1. **Створи новий репозиторій:**

   ```bash
   mkdir mock-api-contract-tests && cd mock-api-contract-tests
   git init
   ```

2. **Поклади `openapi.yaml`** — або сам створи, або взяти приклад (можу дати).

3. **Постав schemathesis:**

   ```bash
   pip install schemathesis
   ```

4. **Мок-сервер (FastAPI чи Flask):**
   Залежно від спеки — можеш швидко згенерувати мок-сервер з `prance` чи `openapi-mock`.

5. **Запуск schemathesis:**

   ```bash
   schemathesis run http://localhost:5000/openapi.yaml
   ```

---

### 🔹 Альтернативи для моків / контрактів:

| Інструмент               | Що робить                                                         |
| ------------------------ | ----------------------------------------------------------------- |
| **Schemathesis**         | Тести на основі OpenAPI (як позитивні, так і fuzzing / негативні) |
| **Prism (by Stoplight)** | Локальний мок-сервер з OpenAPI                                    |
| **Mockoon**              | GUI-додаток для мокання API                                       |
| **OpenAPI Generator**    | Генерація клієнтів, серверів, документації з OpenAPI              |
| **Dredd**                | Перевірка API на відповідність OpenAPI                            |

---

