<div align="center">
  <h1>✌️ Foto Kita Blur & AI Wave Player 🎵</h1>
  <p><i>A fun and interactive Computer Vision project using Python, OpenCV, and MediaPipe!</i></p>

  ![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
  ![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
  ![MediaPipe](https://img.shields.io/badge/MediaPipe-00A67E?style=for-the-badge&logo=mediapipe&logoColor=white)
</div>

---

## ✨ Features

Program ini membaca kamera Anda secara *real-time* dan merespons gerakan tubuh Anda:

* ✌️ **Peace Blur Effect**: Acungkan pose "Peace" (jari telunjuk & tengah ke atas), dan layar akan otomatis menjadi blur (*Gaussian Blur*). Mendukung hingga 2 tangan sekaligus!
* 👋 **Wave to Play Music**: Jika program mendeteksi keberadaan **Wajah Anda** sekaligus mendeteksi **Lambaian Tangan Terbuka (Open Palm + Gerakan ke kiri & kanan)**, program akan otomatis memutar lagu latar secara ajaib!
* 🚀 **Clean UI**: Tampilan kamera bersih tanpa garis-garis pengganggu, murni fokus pada wajah dan tangan Anda.
* 🎵 **Built-in Windows Audio**: Pemutar musik berjalan mulus di belakang layar (asynchronous) menggunakan Windows MCI bawaan tanpa membebani kamera.

---

## 🛠️ Installation

1. **Clone repository ini:**
   ```bash
   git clone https://github.com/djoov/foto-blur.git
   cd foto-blur
   ```

2. **(Opsional) Buat Conda Environment baru (Direkomendasikan Python 3.11/3.12):**
   ```bash
   conda create -n fotoBlur python=3.11
   conda activate fotoBlur
   ```

3. **Install semua dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Siapkan Lagu Anda:**
   Pastikan Anda memasukkan lagu berformat `.mp3` ke dalam folder `assets/` dan mengubah namanya menjadi `foto-blur.mp3`.

---

## 🚀 How to Run

Jalankan script utama melalui terminal:

```bash
python blur.py
```

* **Tips:** Gerakkan telapak tangan Anda yang terbuka ke arah kiri dan kanan secara berulang di depan dada untuk memicu efek musik!
* Tekan tombol `ESC` pada keyboard untuk menutup aplikasi.

---

## 💻 Tech Stack

* **Python**
* **OpenCV** (`cv2`) - Untuk manipulasi frame kamera dan filter blur.
* **MediaPipe** (`mp.solutions`) - Deteksi *Hand Landmarks* dan *Face Detection*.
* **Windows MCI** (`ctypes.windll.winmm`) - Untuk memutar file MP3 secara asynchronous di sistem operasi Windows.

---

## 👩‍💻 About Me

Hi, I'm Clara 👋

I'm a Data Analyst, Educator, and Content Creator who enjoys sharing practical projects, AI tools, and career insights.

📷 **Instagram:** [@claratwork](https://instagram.com/claratwork)

I regularly post:
* 🤖 AI experiments
* 🐍 Python projects
* 📊 Data Analytics tips
* 📈 Career growth content

---

## 🌟 More From Me

![Data Analytics Bootcamp](assets/bootcamp-poster.png)

### Data Analytics Bootcamp for Beginners

**3 sessions. 1 dashboard. 1 Notion portfolio.**

Learn:
* Data Preparation with Google Sheets
* SQL with Google BigQuery
* Dashboard Building with Looker Studio
* Data Analysis with Claude AI

🎁 **Bonus Session**
Build a professional Notion portfolio that you can showcase on LinkedIn.

**Suitable for:**
* Fresh Graduates
* University Students
* Career Switchers

📅 **22, 24, 26 June**
⏰ **19:00 – 21:00 WIB**

🔗 **Register:** [bit.ly/datawithclara](http://bit.ly/datawithclara)
📷 **Instagram:** [@datawithclara](https://instagram.com/datawithclara)

---

<div align="center">
  <i>If you found this project useful, feel free to star ⭐ the repository and follow me for more projects!</i>
</div>
