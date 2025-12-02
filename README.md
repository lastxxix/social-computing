# Social Computing Project

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/lastxxix/social-computing.git
cd social-computing
```

### 2. Create a virtual environment (recommended)
```bash
python3 -m venv .venv
source .venv/bin/activate  # On macOS/Linux
# .venv\Scripts\activate  # On Windows
```

### 3. Install dependencies
```bash
pip3 install -r requirements.txt
```

### 4. Configure environment variables
Copy the `src/.env.example` file to `src/.env` and insert your credentials:
```bash
cp src/.env.example src/.env
# copy src\.env.example src\.env  # On Windows
```

Edit the `.env` file and insert your API key:
```
ELSEVIER_API_KEY = "your-api-key"
```

### Update dependencies
To export installed dependencies to the `requirements.txt` file:
```bash
pip3 freeze > requirements.txt
```
