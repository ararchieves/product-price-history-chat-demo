# Product Price History Dashboard

Demo dashboard for product buy-box price history, backed by Keepa data and a static Chart.js UI.

## Get the code

If you have [Git](https://git-scm.com/downloads) installed, open a terminal, go to the folder where you keep projects, then run:

```bash
git clone https://github.com/ararchieves/product-price-history-chat-demo.git
cd product-price-history-chat-demo
```

Repository: [github.com/ararchieves/product-price-history-chat-demo](https://github.com/ararchieves/product-price-history-chat-demo).

If you do not use Git, open that link in your browser and use **Code → Download ZIP**, then unzip the folder and use it like any other project on your computer.

---

## Open the dashboard (no terminal)

You only need this if you want to **view** the chart in your browser. You do **not** need to type commands.

1. **Install Python** on your computer if you do not already have it. Download it from [python.org](https://www.python.org/downloads/) and run the installer. On Windows, leave the option **“Add python.exe to PATH”** checked if you see it.

2. **Open this project folder** on your computer (the folder that contains `run.py`).

3. **Start the dashboard** using one of these:

   - **Double-click** the file named `run.py`.  
   - If nothing happens, **right-click** `run.py` → **Open with** → choose **Python** or **Python Launcher** (sometimes listed as `python.exe`).

4. A small window may appear, and your **web browser** should open and show the price history page. Leave that window open while you use the dashboard.

5. When you are finished, **close** the small window (or press `Ctrl+C` inside it if it looks like a command window). That stops the local preview server.

**Tip:** Do not rely on opening `visualize.html` by double-clicking it alone; the page needs to run through `run.py` so the data loads correctly in the browser.

---

## Technical overview

### Prerequisites

- [Python 3](https://www.python.org/downloads/) (3.8+ recommended)

### Run the visualization from the terminal

From the **repository root**:

```bash
python run.py
```

This serves the site at **http://127.0.0.1:8080/** and opens **http://127.0.0.1:8080/visualize.html**. Press `Ctrl+C` to stop.

If port `8080` is already in use, stop the other program using that port, or use the alternative below on another port.

### Why not open `visualize.html` directly?

The page loads JSON with `fetch()`, which needs an **http://** URL. Opening the file as `file://` usually breaks that, so use `run.py` (or a local HTTP server).

### Alternative: Python’s built-in HTTP server

From the repo root:

```bash
python -m http.server 8080
```

Then open [http://127.0.0.1:8080/visualize.html](http://127.0.0.1:8080/visualize.html) in your browser (this method does not open the browser for you).

---

## Fetch and clean data (Keepa)

These steps use the `scripts` package and `requirements.txt` (Keepa API + environment variables).

### 1. Install dependencies

From the repository root:

```bash
pip install -r requirements.txt
```

Using a virtual environment is recommended but optional.

To change which products are downloaded from Keepa, edit the **`ASIN_LIST`** in **`scripts/constants.py`** before you run the fetch step below.

### 2. Configure environment variables

Copy `env.example` to `.env` and set your values.

**Windows (Command Prompt or PowerShell):**

```bash
copy env.example .env
```

**macOS or Linux:**

```bash
cp env.example .env
```

Edit `.env` and set **`KEEPA_ACCESS_KEY`** to your [Keepa](https://keepa.com/) API key (see `env.example`).

### 3. Run the scripts

Run from the **repository root** so paths like `tmp/` and `data/` resolve correctly.

**Fetch** product data from Keepa (writes `tmp/products_data.pkl`):

```bash
python -m scripts.fetch_product_data
```

**Clean** the pickle into JSON for the dashboard (reads `tmp/products_data.pkl`, writes under `data/`):

```bash
python -m scripts.clean_data
```

Typical order: **fetch first**, then **clean**. After cleaning, refresh the visualization in the browser to see updated data.
