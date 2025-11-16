# MySQL Setup Guide for Wiki Quiz Generator

## Prerequisites
You need to have MySQL Server installed on your system.

### Download & Install MySQL

#### Windows
1. Download MySQL Community Server from: https://dev.mysql.com/downloads/mysql/
2. Run the installer
3. Choose "Server only" or "Full" installation
4. Configure MySQL Server:
   - Port: 3306 (default)
   - Config Type: Development Computer
   - Service Name: MySQL80 (or similar)
5. Start the service after installation

#### macOS
```bash
# Using Homebrew
brew install mysql
brew services start mysql
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get install mysql-server
sudo systemctl start mysql
```

---

## Setup Steps

### Option 1: Automatic Setup (Recommended)

1. **Activate Python virtual environment:**
```powershell
cd backend
.\myenv\Scripts\Activate.ps1
```

2. **Run the setup script:**
```powershell
python setup_db.py
```

This will:
- Create the `wiki_quiz_db` database
- Create the `quiz_user` user
- Grant necessary privileges
- Initialize tables automatically

### Option 2: Manual Setup

If the automatic setup doesn't work, follow these steps:

1. **Connect to MySQL as root:**
```bash
mysql -u root -p
```
(Enter your MySQL root password when prompted)

2. **Run these SQL commands:**
```sql
-- Create database
CREATE DATABASE IF NOT EXISTS wiki_quiz_db;

-- Create user
CREATE USER IF NOT EXISTS 'quiz_user'@'localhost' IDENTIFIED BY 'quiz_password_123';

-- Grant privileges
GRANT ALL PRIVILEGES ON wiki_quiz_db.* TO 'quiz_user'@'localhost';

-- Refresh privileges
FLUSH PRIVILEGES;

-- Exit
EXIT;
```

---

## Verify Connection

After setup, test the connection:

```powershell
cd backend
.\myenv\Scripts\Activate.ps1
python setup_db.py test
```

Expected output:
```
✓ Connection test successful!
```

---

## Start the Application

Once MySQL is configured and running:

1. **Backend (already running)** - http://127.0.0.1:8000
2. **Frontend** - http://localhost:3000

The backend will automatically create the required tables on startup.

---

## Troubleshooting

### Error: "Can't connect to MySQL server on 'localhost:3306'"
- Check if MySQL service is running
- Verify MySQL is listening on port 3306
- Check firewall settings

### Error: "Access denied for user 'quiz_user'"
- Verify credentials in `backend/main.py` match what you created
- Ensure FLUSH PRIVILEGES was executed

### Error: "Unknown database 'wiki_quiz_db'"
- Re-run the setup script or SQL commands
- Verify database creation with `SHOW DATABASES;`

---

## Configuration

Default credentials (in `backend/main.py`):
- **Host:** localhost
- **Port:** 3306
- **Database:** wiki_quiz_db
- **User:** quiz_user
- **Password:** quiz_password_123

⚠️ **Security Note:** Change these credentials before deploying to production!

---

## Next Steps

After successful MySQL setup:

1. ✅ Backend will auto-initialize tables
2. ✅ Start generating quizzes from Wikipedia
3. ✅ Quiz data will be persisted in the database
4. ✅ Access quiz history from the API: `GET /quizzes`
