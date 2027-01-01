# ⏱️ Gar Stopwatch

Ứng dụng đồng hồ bấm giờ và đếm ngược siêu nhẹ (~13,2 MB), tối giản và tối ưu tài nguyên dành cho **Windows 10 / Windows 11, Linux và macOS**.

#Trang web tải chính thức
``https://w5f5rc6sm2-jpg.github.io/Gar-Stopwatch/
``
## 📸 Giao diện thực tế

<img width="439" height="517" alt="Gar Stopwatch Interface" src="https://github.com/user-attachments/assets/0cdef5f1-0e6f-421a-a048-103da1736a9d" />

## ✨ Tính năng nổi bật

* **Siêu nhẹ & Chạy ngay không cần cài đặt:** Đóng gói gọn trong một file độc lập duy nhất (~13,2 MB), tiêu tốn cực ít RAM và gần như **0% CPU**.
* **Điều khiển siêu nhanh bằng bàn phím:**
  * Bấm **`Space` (Dấu cách):** Bắt đầu / Tạm dừng / Tiếp tục ngay lập tức.
  * Bấm **`L`:** Ghi lại vòng chạy (`Lap`) kèm thời gian chênh lệch từng vòng (`+00:01.25`).
  * Bấm **`R`:** Đặt lại đồng hồ về `00:00.00`.
* **2 Chế độ linh hoạt:**
  * **Bấm giờ (Stopwatch):** Đếm chính xác từng phần trăm giây (`0.01s`), hỗ trợ lưu không giới hạn số vòng.
  * **Đếm ngược (Timer):** Chọn nhanh các mốc phổ biến (`1p`, `5p`, `15p`, `25p` Pomodoro) hoặc tự nhập số phút tùy ý, tự động phát chuông báo nhẹ nhàng đúng giờ kể cả khi thu nhỏ cửa sổ.
* **Ghim luôn nổi trên cùng (`Always on Top`):** Giữ cửa sổ đồng hồ nổi gọn trên mọi ứng dụng khác để tiện theo dõi khi học tập, làm việc hoặc chơi game.
* **Giao diện tối giản Dark Mode:** Tông màu tối dịu mắt, chữ số cố định độ rộng (`tabular-nums`) không bị rung lắc khi nhảy mili-giây.

## 📥 Tải về và sử dụng

Truy cập mục **[Releases](https://github.com)** ở cột bên phải trang này để tải phiên bản **Stable** mới nhất:

### 🪟 Windows 10 / Windows 11
1. Tải về file **`Gar Stopwatch.exe`**.
2. Mở file `.exe` để sử dụng ngay lập tức — không quảng cáo, không cần cài đặt thêm môi trường.

### 🐧 Linux (Ubuntu / Debian / Mint...)
1. Tải về file **`Gar-Stopwatch-Linux`**.
2. Mở **Terminal** tại thư mục tải về, cấp quyền thực thi và chạy:
   ```bash
   chmod +x Gar-Stopwatch-Linux && ./Gar-Stopwatch-Linux
   ```
   *(Nếu máy chưa có sẵn thư viện giao diện cho WebView, cài thêm bằng lệnh: `sudo apt install -y python3-gi gir1.2-gtk-3.0 gir1.2-webkit2-4.1`)*

### 🍎 macOS
1. Tải về file nén dành cho **macOS (`.zip`)** và giải nén.
2. Mở ứng dụng **Gar Stopwatch** (nếu macOS hỏi xác nhận bảo mật từ nhà phát triển bên ngoài, chuột phải vào app chọn **Open**).

## 🛠️ Công nghệ sử dụng

* **Python** + **pywebview** (Edge WebView2 trên Windows / WebKit2GTK trên Linux / WebKit trên macOS)
* **HTML5 / CSS3 / JavaScript** thuần kết hợp **Web Audio API** (tạo âm báo hết giờ không cần file âm thanh ngoài)
* **PyInstaller** & **GitHub Actions** đóng gói đa nền tảng tự động
