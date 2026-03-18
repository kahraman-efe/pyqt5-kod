import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout, QMessageBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class MerhabaApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt5 — Temel Widget'lar")
        self.setMinimumWidth(500)
        self.setStyleSheet("background-color: #1e1e2e; color: white;")
        self.arayuz_olustur()

    def arayuz_olustur(self):
        # Ana layout
        ana_layout = QVBoxLayout()
        ana_layout.setSpacing(15)
        ana_layout.setContentsMargins(40, 40, 40, 40)

        # Başlık etiketi (QLabel)
        baslik = QLabel("👋 Hoş Geldiniz!")
        baslik.setFont(QFont("Arial", 22, QFont.Bold))
        baslik.setAlignment(Qt.AlignCenter)
        ana_layout.addWidget(baslik)

        # Ad girişi (QLineEdit)
        self.ad_input = QLineEdit()
        self.ad_input.setPlaceholderText("Ad Girişi...")
        self.ad_input.setStyleSheet("""
            QLineEdit {
                background: #2a2a3e;
                border: 1px solid #555;
                border-radius: 6px;
                padding: 10px;
                color: white;
                font-size: 14px;
            }
        """)
        ana_layout.addWidget(self.ad_input)

        # Soyad girişi (QLineEdit)
        self.soyad_input = QLineEdit()
        self.soyad_input.setPlaceholderText("Soyad Girişi...")
        self.soyad_input.setStyleSheet(self.ad_input.styleSheet())
        ana_layout.addWidget(self.soyad_input)

        # Butonlar için yatay layout (HBox)
        buton_layout = QHBoxLayout()

        # Merhaba De butonu (QPushButton)
        merhaba_btn = QPushButton("👋 Merhaba De!")
        merhaba_btn.setStyleSheet("background-color: #3a5fc8; padding: 10px; border-radius: 6px; color: white;")
        merhaba_btn.clicked.connect(self.merhaba_de)  # Sinyal-Slot bağlantısı
        buton_layout.addWidget(merhaba_btn)

        # Temizle butonu
        temizle_btn = QPushButton("🗑 Temizle")
        temizle_btn.setStyleSheet("background-color: #8b2222; padding: 10px; border-radius: 6px; color: white;")
        temizle_btn.clicked.connect(self.temizle)
        buton_layout.addWidget(temizle_btn)

        # Hakkında butonu (QMessageBox gösterir)
        hakkinda_btn = QPushButton("ℹ Hakkında")
        hakkinda_btn.setStyleSheet("background-color: #2d7a3a; padding: 10px; border-radius: 6px; color: white;")
        hakkinda_btn.clicked.connect(self.hakkinda)
        buton_layout.addWidget(hakkinda_btn)

        ana_layout.addLayout(buton_layout)

        # Sonuç etiketi
        self.sonuc_label = QLabel("")
        self.sonuc_label.setAlignment(Qt.AlignCenter)
        self.sonuc_label.setStyleSheet("""
            background-color: #1a3a2a;
            border: 2px solid #3dba6e;
            border-radius: 8px;
            padding: 12px;
            font-size: 16px;
            color: #3dba6e;
        """)
        self.sonuc_label.hide()
        ana_layout.addWidget(self.sonuc_label)

        self.setLayout(ana_layout)

    def merhaba_de(self):
        """Sinyal-Slot: butona tıklanınca bu metot çalışır"""
        ad = self.ad_input.text().strip()
        soyad = self.soyad_input.text().strip()
        if ad and soyad:
            self.sonuc_label.setText(f"🎉  Merhaba, {ad.upper()} {soyad.upper()}!")
            self.sonuc_label.show()
        else:
            QMessageBox.warning(self, "Uyarı", "Lütfen ad ve soyad giriniz!")

    def temizle(self):
        self.ad_input.clear()
        self.soyad_input.clear()
        self.sonuc_label.hide()

    def hakkinda(self):
        QMessageBox.information(self, "Hakkında", "PyQt5 Temel Widget'lar\nVersiyon: 1.0")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pencere = MerhabaApp()
    pencere.show()
    sys.exit(app.exec_())