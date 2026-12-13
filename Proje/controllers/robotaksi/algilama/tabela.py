import cv2
from ultralytics import YOLO
import ayarlar


class TabelaAlgilayici:
    def __init__(self):
        # Model bir kez yuklenir; her karede yuklemek cok yavas olurdu
        self.model = YOLO(ayarlar.MODEL_YOLU)

    def algila(self, goruntu):
        # goruntu BGR (OpenCV) olmali; ultralytics bunu kabul eder
        sonuc = self.model.predict(
            goruntu,
            imgsz=ayarlar.YOLO_GORUNTU_BOYUTU,
            conf=ayarlar.YOLO_GUVEN_ESIGI,
            verbose=False,
        )[0]
        liste = []
        for kutu in sonuc.boxes:
            x1, y1, x2, y2 = map(int, kutu.xyxy[0].tolist())
            ad = self.model.names[int(kutu.cls[0])]
            guven = float(kutu.conf[0])
            liste.append((x1, y1, x2, y2, ad, guven))
        return liste

    def ciz(self, goruntu, sonuclar):
        # Kutu + "ad skor" yazisi (ornek: dur 0.92)
        for x1, y1, x2, y2, ad, guven in sonuclar:
            cv2.rectangle(goruntu, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(goruntu, f"{ad} {guven:.2f}", (x1, max(15, y1 - 6)),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
        return goruntu