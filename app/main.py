from fastapi import FastAPI,Form
import torch
from torch import dtype
from fastapi.templating import Jinja2Templates
from fastapi import Request

from core.model_architecture import IrisModel
templates = Jinja2Templates(directory="app/templates")
app = FastAPI(title="Iris Model")

model = IrisModel()
model.load_state_dict(torch.load("models/iris_Classification_model.pth"))

model.eval()
class_name = ['Iris-setosa', 'Iris-versicolor', 'Iris-virginica']

@app.get("/")
def ana_sayfa(request :Request):
    return templates.TemplateResponse(request=request,name="index.html")

@app.post("/tahmin_et")
def tahmin_et(
        request:Request,
        SepalLengthCm :float = Form(...) ,
        SepalWidthCm :float = Form(...),
        PetalLengthCm:float = Form(...),
        PetalWidthCm:float = Form(...)
):
    input_tensor = torch.tensor([[SepalLengthCm ,SepalWidthCm,PetalLengthCm,PetalWidthCm] ],dtype=torch.float32)
    with torch.inference_mode():
        output = model(input_tensor)
        prediction = torch.argmax(output,dim=1).item()
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context ={"request":request,"sonuc" : class_name[prediction]}
    )
