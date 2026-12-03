import logging
from pathlib import Path

from fastapi import APIRouter, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

router = APIRouter()
logger = logging.getLogger("insurance_app")
templates = Jinja2Templates(
    directory=str(Path(__file__).resolve().parents[1] / "templates")
)


def render_form(
    request: Request,
    *,
    result_message: str | None = None,
    form_data: dict | None = None,
):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "result_message": result_message,
            "form_data": form_data or {},
        },
    )


@router.get("/", response_class=HTMLResponse)
def home(request: Request):
    return render_form(request)


@router.post("/submit", response_class=HTMLResponse)
def submit_form(
    request: Request,
    age: int = Form(...),
    sex: str = Form(...),
    bmi: float = Form(...),
    children: int = Form(...),
    smoker: str = Form(...),
    region: str = Form(...),
):
    form_data = {
        "age": age,
        "sex": sex,
        "bmi": bmi,
        "children": children,
        "smoker": smoker,
        "region": region,
    }

    logger.info(
        "Insurance form submitted: age=%s sex=%s bmi=%s children=%s "
        "smoker=%s region=%s output=not_generated (ML model not configured)",
        age,
        sex,
        bmi,
        children,
        smoker,
        region,
    )
    return render_form(
        request,
        form_data=form_data,
        result_message="Thank you! Your details have been submitted successfully.",
    )
