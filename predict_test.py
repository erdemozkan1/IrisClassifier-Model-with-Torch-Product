import torch
from core.model_architecture import IrisModel
def test_model():
    model = IrisModel()

    MODEL_PATH = "models/iris_Classification_model.pth"

    try:
        model.load_state_dict(torch.load(MODEL_PATH))

        model.eval()

        print("Başarılı : Model Mimarisi ve Ağrılıklar Eşleşti")

    except Exception as e:
        print(f"Model Dosyayısı yüklenirken hata oluştu : {e}")
