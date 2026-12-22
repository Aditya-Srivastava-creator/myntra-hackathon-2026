# 👗 Myntra Smart Outfit Builder & Size-Confidence Storefront

An intelligent fashion storefront built for the **Myntra TechGration Hackathon 2026** that eliminates online sizing guesswork and helps shoppers curate complete looks in seconds.

## 🚀 Key Highlights & Features

* **📏 Size-Confidence Advisor:** Calculates personalized size recommendations (**S, M, L, XL**) alongside a dynamic **Fit Confidence Score (%)** using user height, weight, and preferred fit style (*Slim, Regular, or Relaxed*).
* **🧥 Mix & Match Outfit Builder:** Interactive styling canvas allowing users to pair tops, bottoms, and footwear together, save complete looks, and generate shareable outfit links.
* **🛍️ Smart-Filtered Product Catalog:** Browse curated fashion items with instant category and style filtering backed by a fast REST API.
* **🛒 Seamless Cart & Mock Checkout:** Add individual items or full outfits directly to the cart with a smooth end-to-end checkout flow.
* **📊 Live Store Insights & Fit Feedback:** Collects post-order fit feedback to dynamically update storefront sizing accuracy metrics.

## 🛠️ Tech Stack

* **Backend:** Python, FastAPI, Uvicorn
* **Frontend:** HTML5, CSS3, Vanilla JavaScript (served directly via FastAPI static files)
* **Architecture:** Modular REST API (`backend/main.py`, `backend/data.py`) paired with a responsive single-page storefront (`static/index.html`, `static/app.js`).

## ⚙️ How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   cd myntra-hackathon-2026
   ```

2. **Install dependencies:**
   ```bash
   pip install fastapi uvicorn
   ```

3. **Start the server:**
   ```bash
   python -m uvicorn backend.main:app --reload
   ```

4. **Open in browser:**
   Visit `http://localhost:8000`
   Visit `http://localhost:8000`
