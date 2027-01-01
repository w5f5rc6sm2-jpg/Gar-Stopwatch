# ⏱️ Gar Stopwatch

Ứng dụng đồng hồ bấm giờ và đếm ngược siêu nhẹ (~13,2 MB), tối giản và tối ưu tài nguyên dành cho **Windows 10 / Windows 11**.

## 📸 Giao diện thực tế

<img width="439" height="517" alt="image" src="https://github.com/user-attachments/assets/0cdef5f1-0e6f-421a-a048-103da1736a9d" />


## ✨ Tính năng nổi bật

* **Siêu nhẹ & Chạy ngay không cần cài đặt:** Đóng gói gọn trong một file `.exe` duy nhất chỉ **13,2 MB**, ăn cực ít RAM và gần như **0% CPU**.
* **Điều khiển siêu nhanh bằng bàn phím:**
  * Bấm **`Space` (Dấu cách):** Bắt đầu / Tạm dừng / Tiếp tục ngay lập tức.
  * Bấm **`L`:** Ghi lại vòng chạy (`Lap`) kèm thời gian chênh lệch từng vòng (`+00:01.25`).
  * Bấm **`R`:** Đặt lại đồng hồ về `00:00.00`.
* **2 Chế độ linh hoạt:**
  * **Bấm giờ (Stopwatch):** Đếm chính xác từng phần trăm giây (`0.01s`), hỗ trợ lưu không giới hạn số vòng.
  * **Đếm ngược (Timer):** Chọn nhanh các mốc phổ biến (`1p`, `5p`, `15p`, `25p` Pomodoro) hoặc tự nhập số phút tùy ý, tự động phát chuông báo nhẹ nhàng khi hết giờ.
* **Ghim luôn nổi trên cùng (`Always on Top`):** Giữ cửa sổ đồng hồ nổi gọn trên mọi ứng dụng khác để tiện theo dõi khi học tập, làm việc hoặc chơi game.
* **Giao diện tối giản chuẩn Windows 11:** Tông màu tối (Dark Mode) dịu mắt, chữ số cố định độ rộng (`tabular-nums`) không bị rung lắc khi nhảy mili-giây.

## 📥 Tải về và sử dụng

1. Truy cập mục **Releases** ở cột bên phải trang này.
2. Tải về file **`Gar Stopwatch.exe`** trong phiên bản mới nhất (`v1.0.0`).
3. Mở file `.exe` để sử dụng ngay lập tức — không quảng cáo, không cần cài đặt thêm bất kỳ môi trường nào.

## 🛠️ Công nghệ sử dụng

* **Python** + **pywebview** (Microsoft Edge WebView2)
* **HTML5 / CSS3 / JavaScript** thuần kết hợp **Web Audio API** (tạo âm báo hết giờ không cần file âm thanh ngoài)
* **PyInstaller** đóng gói độc lập
