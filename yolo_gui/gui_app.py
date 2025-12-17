import sys
import cv2
from ultralytics import YOLO
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QPushButton,
    QFileDialog, QHBoxLayout, QVBoxLayout, QMessageBox, QFrame
)
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtCore import Qt


class YoloGUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Neural Vision – Object Detection")
        self.setGeometry(100, 80, 1300, 760)

        self.setStyleSheet("""
            QWidget {
                background-color: #0b0f1a;
                color: #e5e7eb;
                font-family: 'Segoe UI';
            }
        """)

        self.model = YOLO("best.pt")
        self.original_image = None
        self.result_image = None

        self.init_ui()

    def init_ui(self):
        # ===== HEADER =====
        title = QLabel("NEURAL VISION")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("""
            font-size: 42px;        /* 🔥 BÜYÜK AMA ABARTISIZ */
            font-weight: 800;
            letter-spacing: 6px;
            margin-bottom: 0px;
            color: qlineargradient(
                x1:0, y1:0, x2:1, y2:0,
                stop:0 #38bdf8,
                stop:1 #a78bfa
            );
        """)

        subtitle = QLabel("YOLOv8 | Bileklik & Saat Nesne Algılama Sistemi")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("""
            font-size: 16px;        /* 🔥 ÇOK AZ BÜYÜTÜLDÜ */
            color: #9ca3af;
            margin-top: -8px;      /* 🔥 YUKARI ÇEKİLDİ */
            margin-bottom: 6px;
        """)

        # ===== IMAGE PANELS =====
        self.lbl_original = self.create_image_panel("INPUT")
        self.lbl_result = self.create_image_panel("OUTPUT")

        img_layout = QHBoxLayout()
        img_layout.setSpacing(26)
        img_layout.addWidget(self.glass_card(self.lbl_original))
        img_layout.addWidget(self.glass_card(self.lbl_result))

        # ===== COUNTER =====
        self.lbl_count = QLabel("Bileklik: 0   ⦿   Saat: 0")
        self.lbl_count.setAlignment(Qt.AlignCenter)
        self.lbl_count.setStyleSheet("""
            font-size: 17px;
            font-weight: 600;
            padding: 12px;
            border-radius: 14px;
            background-color: rgba(255,255,255,0.06);
            border: 1px solid rgba(255,255,255,0.12);
        """)

        # ===== BUTTONS =====
        btn_select = self.neon_button("GÖRSEL YÜKLE", "#38bdf8")
        btn_test   = self.neon_button("ANALİZ ET", "#a78bfa")
        btn_save   = self.neon_button("SONUCU KAYDET", "#22c55e")

        btn_select.clicked.connect(self.select_image)
        btn_test.clicked.connect(self.test_image)
        btn_save.clicked.connect(self.save_image)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(18)
        btn_layout.addStretch()
        btn_layout.addWidget(btn_select)
        btn_layout.addWidget(btn_test)
        btn_layout.addWidget(btn_save)
        btn_layout.addStretch()

        # ===== MAIN LAYOUT =====
        main = QVBoxLayout()
        main.setContentsMargins(40, 4, 40, 18)   # 🔥 HER ŞEY YUKARI ÇEKİLDİ
        main.addWidget(title)
        main.addWidget(subtitle)
        main.addSpacing(2)
        main.addLayout(img_layout)
        main.addSpacing(10)
        main.addWidget(self.lbl_count)
        main.addSpacing(10)
        main.addLayout(btn_layout)

        self.setLayout(main)

    # ===== UI COMPONENTS =====
    def create_image_panel(self, text):
        label = QLabel(text)
        label.setAlignment(Qt.AlignCenter)
        label.setFixedSize(520, 400)
        label.setStyleSheet("""
            background-color: rgba(255,255,255,0.04);
            border-radius: 14px;
            border: 1px dashed rgba(255,255,255,0.18);
            color: #9ca3af;
            font-size: 13px;
            letter-spacing: 2px;
        """)
        return label

    def glass_card(self, widget):
        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: rgba(255,255,255,0.06);
                border-radius: 20px;
                border: 1px solid rgba(255,255,255,0.14);
            }
        """)
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)
        layout.addWidget(widget)
        card.setLayout(layout)
        return card

    def neon_button(self, text, glow):
        btn = QPushButton(text)
        btn.setFixedHeight(44)
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                border: 2px solid {glow};
                color: {glow};
                border-radius: 14px;
                font-size: 14px;
                font-weight: 700;
                letter-spacing: 1px;
                padding: 8px 24px;
            }}
            QPushButton:hover {{
                background-color: {glow};
                color: #020617;
            }}
        """)
        return btn

    # ===== LOGIC =====
    def select_image(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Görsel Seç", "", "Images (*.png *.jpg *.jpeg)"
        )
        if path:
            self.original_image = cv2.imread(path)
            self.show_image(self.original_image, self.lbl_original)
            self.lbl_result.clear()
            self.lbl_count.setText("Bileklik: 0   ⦿   Saat: 0")

    def test_image(self):
        if self.original_image is None:
            QMessageBox.warning(self, "Uyarı", "Önce bir görsel seç.")
            return

        results = self.model.predict(self.original_image, conf=0.25, verbose=False)
        annotated = self.original_image.copy()

        bileklik, saat = 0, 0

        for r in results:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                if cls_id == 0:
                    label, color = "Bileklik", (34, 197, 94)
                    bileklik += 1
                elif cls_id == 1:
                    label, color = "Saat", (56, 189, 248)
                    saat += 1
                else:
                    continue

                cv2.rectangle(annotated, (x1, y1), (x2, y2), color, 2)
                cv2.putText(
                    annotated, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2
                )

        self.result_image = annotated
        self.show_image(self.result_image, self.lbl_result)
        self.lbl_count.setText(f"Bileklik: {bileklik}   ⦿   Saat: {saat}")

    def save_image(self):
        if self.result_image is None:
            return

        path, _ = QFileDialog.getSaveFileName(
            self, "Kaydet", "result.jpg", "Images (*.jpg *.png)"
        )
        if path:
            cv2.imwrite(path, self.result_image)

    def show_image(self, img, label):
        rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb.shape
        qt_img = QImage(rgb.data, w, h, ch * w, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(qt_img)
        label.setPixmap(
            pixmap.scaled(label.width(), label.height(), Qt.KeepAspectRatio)
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = YoloGUI()
    window.show()
    sys.exit(app.exec_())
