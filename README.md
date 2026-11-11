# Real Estate Management System

A Python and MySQL command-line project developed as a Class 12 project. It provides basic account registration/login and lets users enter the system as a seller or buyer.

## Features

- User registration and login
- Seller menu for adding, displaying, searching, updating and deleting plots and houses
- Buyer menu for displaying and searching available plots and houses
- MySQL database storage for users, plots and houses
- Property details include area, cost, location, route, landmark and selected facilities

## Technologies used

- Python 3
- MySQL
- `mysql-connector-python`

## Project structure

```text
real-estate-management-system/
├── main.py                 # Application entry point
├── src/
│   ├── remenu.py           # Registration/login flow and buyer/seller menus
│   ├── rep.py              # MySQL operations and property functions
│   └── __init__.py
├── database/
│   └── schema.sql          # Database and table definitions
├── docs/                   # Project report and design notes
├── screenshots/            # Add screenshots of the running project here
├── .env.example            # Example database configuration
├── .gitignore
└── requirements.txt
```

## Requirements

- Python 3 installed
- MySQL Server installed and running
- A MySQL account with permission to create/use the `REAL_ESTATE` database

## Setup

1. **Clone or download this repository.**

   ```bash
   git clone https://github.com/YOUR-USERNAME/real-estate-management-system.git
   cd real-estate-management-system
   ```

2. **Create the database and tables.** Open MySQL Workbench or the MySQL command line and run the contents of `database/schema.sql`.

3. **Install the Python dependency.**

   ```bash
   python -m pip install -r requirements.txt
   ```

4. **Configure your database connection.** Copy `.env.example` as a reference and set the environment variables `DB_HOST`, `DB_USER`, `DB_PASSWORD`, and `DB_NAME` in your terminal or IDE run configuration. Do not commit your real password or a `.env` file.

   Example for a local terminal (replace the values with your own):

   ```bash
   # Windows PowerShell
   $env:DB_HOST="localhost"
   $env:DB_USER="root"
   $env:DB_PASSWORD="your_mysql_password"
   $env:DB_NAME="REAL_ESTATE"
   ```

5. **Run the application.**

   ```bash
   python main.py
   ```

## How to use

1. Register a new account or log in with an existing account.
2. Choose whether to continue as a seller or buyer.
3. Sellers can manage their own plot and house listings.
4. Buyers can view and search plot and house listings.

## Database design

The project uses three tables:

- `user`: account name, phone number, email and password field
- `plot`: plot details, owner/contact details and facilities
- `house`: house details (including BHK, square feet and storeys), owner/contact details and facilities

The supplied table-design document and Python source have a small mismatch in the `Plot` table columns. The included `schema.sql` follows the column names expected by the Python code (`oname` and `username` separately). Compare it with the database you originally created before using it with existing data.

## Important project notes

This repository organizes the code you supplied; it is not a complete security or reliability rewrite. Before using it with real user information, the original program should be improved. In particular:

- SQL statements currently build queries using string formatting. Use parameterized queries to prevent SQL injection.
- The original login stores/compares a short plain-text password. Use secure password hashing and a longer password policy.
- Some update/delete actions are called both inside the owner-verification functions and again from the menu. This can cause an operation to run twice; review those call paths.
- The current source has several field-name/variable/column update inconsistencies that should be tested and corrected.
- The database connection check should call `mycon.is_connected()` as a method.

Use sample data only while testing. Do not upload real passwords, phone numbers, email addresses, or database credentials.

## Credits

Class 12 Real Estate Management System project.
