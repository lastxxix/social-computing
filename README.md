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

## Project Structure

```
social-computing/
├── data/               # Raw and processed data
├── graphs/             # Generated network graphs (JSON format)
├── html/               # Interactive network visualizations
├── src/
│   ├── 0_data/        # Data collection and preprocessing notebooks
│   ├── 1_dmif_coauthorship/  # Co-authorship network analysis
│   └── utils/         # Utility modules for data serialization
├── tex/               # LaTeX report files
└── requirements.txt   # Python dependencies
```

## Reproduce the Analysis

To reproduce the co-authorship network analysis, execute the notebooks in the following order:

1. **Generate graphs**: Run `src/1_dmif_coauthorship/1_graphs.ipynb`
2. **Analyze networks**: Run `src/1_dmif_coauthorship/2_analysis.ipynb`

You can open the notebooks with:
```bash
jupyter notebook src/1_dmif_coauthorship/
```

## Development

### Update dependencies
To export installed dependencies to the `requirements.txt` file:
```bash
pip3 freeze > requirements.txt
```
