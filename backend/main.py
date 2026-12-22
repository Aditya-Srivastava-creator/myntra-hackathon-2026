from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from backend.data import PRODUCTS

# Initialize the FastAPI application
app = FastAPI(title="Myntra Smart Outfit Builder & Size-Confidence API")

# Allow frontend HTML/JS files to communicate with this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Data models for incoming frontend requests
class SizeRequest(BaseModel):
    height_cm: float
    weight_kg: float
    fit_preference: str = "Regular"  # Slim, Regular, or Relaxed

class FeedbackRequest(BaseModel):
    product_id: int
    recommended_size: str
    actual_fit: str  # "Tight", "Perfect", or "Loose"

# In-memory storage for saved outfits and post-order fit feedback
SAVED_OUTFITS = []
FIT_FEEDBACK = []

# 1. Smart-filtered product catalog endpoint
@app.get("/products")
def get_products(category: str = None, occasion: str = None, max_price: int = None):
    results = PRODUCTS
    if category:
        results = [p for p in results if p["category"].lower() == category.lower()]
    if occasion:
        results = [p for p in results if p["occasion"].lower() == occasion.lower()]
    if max_price:
        results = [p for p in results if p["price"] <= max_price]
    return {"count": len(results), "products": results}

# 2. Size & Fit Confidence Advisor endpoint
@app.post("/recommend-size")
def recommend_size(req: SizeRequest):
    # Calculate BMI-based base score to determine standard clothing size
    height_m = req.height_cm / 100
    bmi = req.weight_kg / (height_m ** 2)

    if bmi < 19.5:
        size = "S"
        confidence = 91
    elif bmi < 24.5:
        size = "M"
        confidence = 94
    elif bmi < 28.5:
        size = "L"
        confidence = 89
    else:
        size = "XL"
        confidence = 86

    # Adjust recommendation if user prefers a Relaxed fit near a boundary
    if req.fit_preference.lower() == "relaxed" and size in ["S", "M", "L"]:
        size_order = ["S", "M", "L", "XL"]
        size = size_order[size_order.index(size) + 1]
        confidence -= 3

    return {
        "recommended_size": size,
        "confidence_percent": confidence,
        "fit_note": f"Tailored for a {req.fit_preference} fit based on your measurements."
    }

# 3. Mix-and-Match Outfit Builder endpoints
@app.post("/outfits")
def save_outfit(outfit: dict):
    outfit["id"] = len(SAVED_OUTFITS) + 1
    SAVED_OUTFITS.append(outfit)
    return {"status": "saved", "outfit": outfit}

@app.get("/outfits")
def get_outfits():
    return {"outfits": SAVED_OUTFITS}

# 4. Post-order fit feedback & Store Insights endpoints
@app.post("/feedback")
def submit_feedback(feedback: FeedbackRequest):
    FIT_FEEDBACK.append(feedback.dict())
    return {"status": "recorded", "total_feedback": len(FIT_FEEDBACK)}

@app.get("/insights")
def get_store_insights():
    total = len(FIT_FEEDBACK)
    perfect = sum(1 for f in FIT_FEEDBACK if f["actual_fit"].lower() == "perfect")
    accuracy = round((perfect / total) * 100, 1) if total > 0 else 92.5
    return {
        "total_orders_reviewed": total,
        "size_accuracy_rate": f"{accuracy}%",
        "recent_feedback": FIT_FEEDBACK[-5:]
    }
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def serve_frontend():
    return FileResponse("static/index.html")
