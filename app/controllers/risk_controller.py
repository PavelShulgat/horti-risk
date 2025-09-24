from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import JSONResponse
from app.services.service_tomato_tuta import TomatoTutaModel
from app.services.service_cucumber_tetranychus import CucumberTetranychusModel

router = APIRouter()

# Central model registry mapping
MODEL_REGISTRY = {
    ("tomato", "tuta_absoluta"): TomatoTutaModel(),
    ("cucumber", "tetranychus_urticae"): CucumberTetranychusModel(),
    # Add more models here as needed
}

@router.post("/{crop}/{issue}")
async def analyze_risk(crop: str, issue: str, request: Request):
    try:
        data = await request.json()
        key = (crop.lower(), issue.lower())

        model = MODEL_REGISTRY.get(key)
        if not model:
            raise HTTPException(status_code=404, detail="Model not found")
        
        result = model.run_model(data)
        return JSONResponse(content=result)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")