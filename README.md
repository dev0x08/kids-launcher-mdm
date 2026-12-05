<!-- Shields from shields.io -->
[![][shield-license]][license]

# Kids Launcher — Quản lý điện thoại trẻ em

Kids Launcher là màn hình chính Android dành cho điện thoại của trẻ, đồng thời là ứng dụng kiểm soát của phụ huynh ở chế độ [Device Owner](https://developer.android.com/work/dpc/build-dpc). Ứng dụng kết nối với [`kid-phone-server`][server-repo], trang quản trị tự lưu trữ để phụ huynh quản lý danh sách ứng dụng được phép, lịch ngủ và thời gian sử dụng, chế độ kiosk (khóa tác vụ), giới hạn Wi-Fi/Bluetooth và mã PIN dự phòng khi điện thoại không thể kết nối máy chủ.

Màn hình chính được thiết kế tối giản: ngày, giờ và hình nền. Vuốt lên để mở danh sách ứng dụng được phép.

## Tính năng

- **Đăng ký thiết bị:** kết nối với [`kid-phone-server`][server-repo] bằng mã ngắn dùng một lần, nhập trong Cài đặt; không bắt buộc quét QR.
- **Danh sách ứng dụng được phép:** tạm ngừng hoặc ẩn các ứng dụng không được cho phép rõ ràng, cấu hình từ trang quản trị.
- **Chế độ kiosk (khóa tác vụ):** tùy chỉnh theo từng thiết bị các thành phần hệ thống còn khả dụng (thanh trạng thái, thông báo, nút Home, ứng dụng gần đây, menu nguồn và màn hình khóa).
- **Lịch ngủ và thời gian sử dụng:** thực thi ngay cả khi ngoại tuyến theo đồng hồ thiết bị.
- **Giới hạn Wi-Fi/Bluetooth:** mở, giới hạn hoặc tắt (tùy phiên bản).
- **PIN dự phòng ngoại tuyến:** phụ huynh thiết lập mã, xác minh hoàn toàn ngoại tuyến bằng PBKDF2 với giá trị băm lưu cục bộ; tạm dỡ giới hạn khi điện thoại không thể kết nối máy chủ.
- **Cài đặt được bảo vệ bằng PIN:** dùng cùng mã để bảo vệ cấu hình đăng ký và đồng bộ; có tùy chọn tạm dừng mọi giới hạn trong trường hợp khẩn cấp.
- **Tự cập nhật:** máy chủ có thể cập nhật launcher không cần thao tác người dùng qua `PackageInstaller` (yêu cầu Device Owner).
- **Danh sách ứng dụng:** hiển thị ứng dụng hiện được phép, có danh sách ứng dụng ẩn do phụ huynh cấu hình.

## Giấy phép

Kids Launcher được cấp phép theo [GNU GPLv3 hoặc mới hơn][license].

Màn hình danh sách ứng dụng bắt nguồn từ [µLauncher của Josia Pietsch][ulauncher-repo] (phát triển từ [Launcher của Finn Glas][original-repo]); phần mã đó vẫn tuân theo [giấy phép MIT gốc][license-mit]. Các phần còn lại — hệ thống kiểm soát của phụ huynh, màn hình chính và tổng thể ứng dụng — là mã nguồn của dự án này.

---

- [Máy chủ trong bản fork](https://github.com/dev0x08/kid-phone-server)

  [server-repo]: https://github.com/siesta5787/kid-phone-server
  [original-repo]: https://github.com/finnmglas/Launcher
  [ulauncher-repo]: https://github.com/jrpie/launcher
  [shield-license]: https://img.shields.io/badge/license-GPLv3-007ec6?style=flat
  [license]: LICENSE
  [license-mit]: LICENSE-MIT-UPSTREAM
