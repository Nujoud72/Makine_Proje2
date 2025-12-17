

# YOLOv8 ile Bileklik ve Saat Nesne Tespiti
## Makine Öğrenmesi Proje Ödevi

## Proje Tanımı
Bu projede, YOLOv8 derin öğrenme modeli kullanılarak görseller üzerinde bileklik ve saat nesnelerinin otomatik olarak tespit edilmesi amaçlanmıştır.  
Model, tamamen proje kapsamında oluşturulan ve etiketlenen bir veri seti ile eğitilmiş, ardından PyQt5 tabanlı masaüstü bir grafik arayüz ile kullanıcıya sunulmuştur.

Proje, uçtan uca bir nesne tespit sürecini kapsamaktadır:
- Veri seti oluşturma  
- Etiketleme  
- Model eğitimi  
- Performans değerlendirme  
- Grafik arayüz entegrasyonu  

---

## Veri Seti Bilgileri
- **Sınıf Sayısı:** 2  
  - `0 → Bileklik`  
  - `1 → Saat`
- **Toplam Görüntü Sayısı:** 200  
  - 100 Bileklik  
  - 100 Saat
- **Etiketleme Formatı:** YOLO (.txt)  
- **Görüntü Formatı:** .jpg / .jpeg  
- **Veri Ayrımı:**  
  - Eğitim (train)  
  - Doğrulama (val)

Veri seti tamamen proje sahibi tarafından toplanmış ve manuel olarak etiketlenmiştir.

---

## Model Eğitimi
- **Model:** YOLOv8n  
- **Epoch Sayısı:** 50  
- **Görüntü Boyutu:** 640 × 640  
- **Batch Size:** 16  
- **Eğitim Ortamı:** Google Colab (GPU)

### Eğitim Sonuçları (Özet)
- **Genel mAP50:** ≈ 0.93  
- **Bileklik mAP50:** ≈ 0.99  
- **Saat mAP50:** ≈ 0.87  

Eğitim sonucunda en iyi performansı veren model ağırlıkları **best.pt** dosyası olarak kaydedilmiştir.

---

## Grafik Arayüz (PyQt5)
Proje kapsamında geliştirilen masaüstü uygulama ile kullanıcı:
- Bilgisayarından bir görüntü seçebilir  
- YOLOv8 modeli ile nesne tespiti yapabilir  
- Tespit edilen nesneleri görsel üzerinde bounding box ile görebilir  
- Bileklik ve saat nesnelerinin sayısını anlık olarak görüntüleyebilir  
- Etiketlenmiş sonucu bilgisayarına kaydedebilir  

Arayüz, PyQt5 kullanılarak modern ve kullanıcı dostu bir tasarım ile geliştirilmiştir.

---

## Kurulum ve Çalıştırma

### Gerekli Kütüphaneler
```bash
pip install ultralytics
pip install pyqt5
pip install opencv-python
```

### Uygulamayı Çalıştırma
```bash
python gui_app.py
```
## Kullanılan Teknolojiler
- Python
- YOLOv8 (Ultralytics)
- PyTorch
- PyQt5
- OpenCV
- Google Colab

## Proje Dosya Yapısı
```text
yolo_gui/
├── README.md
├── gui_app.py
├── best.pt
├── data.yaml
└── Makine Proje2.ipynb
```

## Akademik Dürüstlük

Bu projede kullanılan veri seti, etiketleme işlemleri ve yazılım kodları tamamen proje sahibine aittir.
Hazır veri seti veya kopya proje kullanılmamıştır.

## Proje Sahibi:
NUJOUD ALKHATIB
Bilgisayar Mühendisliği
Makine Öğrenmesi Dersi