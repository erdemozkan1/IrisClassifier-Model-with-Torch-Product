# 🌸 Iris Çiçeği Sınıflandırma Web Uygulaması

Bu proje, Makine Öğrenimi (Deep Learning) teknikleri kullanılarak eğitilen bir modelin, **FastAPI** ve **Docker** kullanılarak bir web ürününe dönüştürülmüş halidir. Kullanıcılar çiçek ölçümlerini girerek tür tahminini anlık olarak alabilirler.

## 🚀 Özellikler
* **Deep Learning:** PyTorch ile eğitilmiş Iris sınıflandırma modeli.
* **Modern API:** FastAPI ile hızlı ve dökümante edilmiş backend.
* **Şık Arayüz:** Jinja2 templates kullanılarak oluşturulmuş kullanıcı formu.
* **Taşınabilirlik:** Docker konteyner yapısı sayesinde her ortamda aynı çalışma garantisi.

## 📁 Proje Yapısı
```text
Iris Model/
├── app/
│   ├── main.py            # API ve Route tanımları
│   └── templates/         # HTML arayüz dosyaları
├── core/
│   └── model_architecture.py  # Sinir ağı mimarisi
├── models/
│   └── iris_model.pth     # Eğitilmiş ağırlıklar
├── Dockerfile             # Docker imaj tarifi
├── requirements.txt       # Gerekli kütüphaneler
└── .gitignore             # Git dışı dosyalar
```
## 🛠️ Kurulum ve Çalıştırma
### 🐳 Docker ile Çalıştırma (Önerilen)

Bilgisayarınızda Docker yüklü ise, projeyi indirdikten sonra terminalden şu komutları çalıştırmanız yeterlidir:

İmajı İnşa Et:

```Bash
docker build -t iris-app .
```
Konteyneri Başlat:

```Bash
docker run -p 8080:80 iris-app
```
Uygulamaya tarayıcınızdan http://localhost:8080 adresinden erişebilirsiniz.

### 🐍 Yerel Geliştirme (Python)

Eğer yerel olarak çalıştırmak isterseniz:

Sanal ortam oluşturun ve aktif edin.

Bağımlılıkları kurun:
```python
pip install -r requirements.txt
```
Uygulamayı başlatın: 
```python
uvicorn app.main:app --reload
```
📊 Model Hakkında
Bu projede kullanılan model, Iris veri seti üzerinde eğitilmiş basit bir Çok Katmanlı Algılayıcı (MLP) mimarisidir. 4 giriş parametresini (Sepal/Petal ölçümleri) alarak 3 farklı Iris türünden (Setosa, Versicolor, Virginica) birini tahmin eder.

Geliştiren: Erdem Özkan
