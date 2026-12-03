# salesAutomation

Automated sales report generator with SQLite, pandas, openpyxl and email delivery.

## What it does

1. Reads sales from a SQLite database.
2. Selects the last 30 days, up to yesterday.
3. Creates an Excel file in `output/`.
4. Sends the file by email.
5. Repeats every day at the time you choose.

The Excel file has four sheets:

| Sheet | Content |
|---|---|
| Resumo | Revenue, number of sales, items sold and average sale value |
| Por Produto | Totals by product |
| Por Vendedor | Totals by salesperson |
| Vendas | Every sale in the period |

## How to run (Windows, Python 3.13)

```powershell
git clone https://github.com/JeffersonSNog/salesAutomation.git
cd salesAutomation
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Fill in `.env` with your email settings, then create the sample sales:

```powershell
.venv\Scripts\python -m data.seed
```

Run once:

```powershell
.venv\Scripts\python main.py
```

Or keep it running on a daily schedule:

```powershell
.venv\Scripts\python scheduler.py
```

## How to run with Docker

Create and fill in `.env` first, then:

```bash
docker compose build
docker compose run --rm sales-automation python -m data.seed
docker compose up
```

## Settings (`.env`)

| Variable | Meaning |
|---|---|
| `REPORT_DAYS` | Number of days in the report |
| `SCHEDULE_TIME` | Daily time, such as `08:00` |
| `SMTP_HOST`, `SMTP_PORT` | Email server and port |
| `SMTP_USE_TLS` | Use STARTTLS (`true` or `false`) |
| `SMTP_USER`, `SMTP_PASSWORD` | Email login |
| `EMAIL_FROM` | Sender |
| `EMAIL_TO` | Recipients, separated by commas |

Do not commit `.env` or a `vendas.db` file with real data.

## Project structure

```
salesAutomation/
├── config.py            # Settings
├── main.py              # Runs the report once
├── scheduler.py         # Runs the report every day
├── email_sender.py      # Sends the email
├── data/seed.py         # Creates sample sales
├── database/vendas.db   # SQLite database
├── report/              # Queries, Excel file and styles
├── Dockerfile
└── docker-compose.yml
```

## Limits

- Supports STARTTLS (usually port 587), but not SSL on port 465.
- Does not support OAuth. Some email providers require an app password or OAuth.
- The scheduler must stay running. A report missed while it is off is not sent later.
- There are no automated tests yet.
