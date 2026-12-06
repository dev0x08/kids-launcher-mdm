<!-- Huy hiệu giấy phép từ shields.io -->
[![][shield-license]][license]

# Kids Launcher — Quản lý điện thoại trẻ em

Ứng dụng màn hình chính Android dành cho trẻ, đồng thời là trình quản lý thiết bị dành cho phụ huynh ở chế độ [chủ sở hữu thiết bị (Device Owner)](https://developer.android.com/work/dpc/build-dpc). Ứng dụng phối hợp với [máy chủ quản trị kid-phone-server][server-repo] để thực thi các quy tắc sử dụng điện thoại.

Đây là bản Việt hóa của [dự án gốc][upstream]. Màn hình chính được thiết kế tối giản. Vuốt lên để mở danh sách ứng dụng được phép.

## Tính năng chính

- **Đăng ký thiết bị:** kết nối máy chủ bằng mã đăng ký dùng một lần; hỗ trợ mã QR thiết lập.
- **Quản lý ứng dụng:** tạm ngừng hoặc ẩn ứng dụng không được phụ huynh cho phép.
- **Nhóm ứng dụng:** đặt giới hạn thời gian sử dụng hằng ngày và khung giờ dùng chung cho mỗi nhóm; cần cấp quyền truy cập dữ liệu sử dụng để tính thời gian.
- **Lịch sử dụng và giờ ngủ:** thiết lập lịch ngày thường, cuối tuần; thực thi ngay cả khi mất kết nối, theo đồng hồ thiết bị.
- **Chế độ khóa tác vụ (kiosk):** giới hạn khả năng truy cập các thành phần hệ thống theo chính sách quản lý.
- **Điều khiển nhanh:** các tùy chọn Wi-Fi, Bluetooth và độ sáng do phụ huynh cấu hình. Các mức giới hạn Wi-Fi/Bluetooth cũ đã bị loại bỏ, không nên nhầm chúng với điều khiển nhanh hiện tại.
- **PIN dự phòng ngoại tuyến:** xác minh bằng PBKDF2 với giá trị băm và salt lưu cục bộ; phụ huynh có thể tạm dỡ giới hạn khi cần.
- **Cài đặt được bảo vệ:** dùng PIN phụ huynh nếu đã thiết lập, có tùy chọn tạm dừng giới hạn trong trường hợp cần xử lý sự cố.
- **Đồng bộ chính sách:** nhận thay đổi từ máy chủ, đồng thời giữ quy tắc đã lưu để tiếp tục áp dụng khi ngoại tuyến.
- **Cập nhật ứng dụng:** hỗ trợ nhận bản cập nhật từ máy chủ thông qua `PackageInstaller` khi có quyền Device Owner.
- **Lọc nội dung:** bộ lọc DNS cục bộ trên thiết bị, quản lý từ máy chủ.

## Yêu cầu và cài đặt

- Android 8.0 trở lên (API 26), bản thử nghiệm tương thích ngược. Android 8.0–8.1 không ép kiosk do thiếu API kiểm tra keyguard an toàn; Android dưới 14 bảo toàn ứng dụng hệ thống và không hỗ trợ đầy đủ tính năng mới. Chưa xác nhận trên thiết bị thực tế.
- Có máy chủ [kid-phone-server][server-repo] hoạt động và tài khoản phụ huynh.
- Một số chức năng yêu cầu quyền Device Owner; việc cài APK thông thường không tự cấp quyền này.
- Đọc [hướng dẫn triển khai máy chủ](https://github.com/dev0x08/kid-phone-server/blob/master/DEPLOY.md) trước khi thiết lập thiết bị. Sao lưu dữ liệu trước khi khôi phục cài đặt gốc và chỉ thiết lập trên thiết bị bạn có quyền quản lý.
- Giải thích rõ cho trẻ về giới hạn, quyền truy cập và dữ liệu được xử lý; duy trì cách liên lạc khẩn cấp và phương án khôi phục của phụ huynh.

## Phát triển

Dự án sử dụng Kotlin, Android SDK và Gradle. Mã nguồn ứng dụng ở thư mục `app/`.

```bash
./gradlew :app:assembleDebug
```

Trên Windows, dùng `gradlew.bat :app:assembleDebug`. Cần cài JDK và Android SDK phù hợp với cấu hình Gradle của dự án. Bản debug không phải bản phát hành đã ký để cập nhật lên thiết bị đang quản lý.

Xem [tài liệu kiến trúc tiếng Việt](HUONG-DAN-KY-THUAT.md) và [tài liệu kỹ thuật chi tiết](CLAUDE.md). Tình trạng build và khả năng hoạt động trên thiết bị thực tế cần được kiểm thử riêng.

## Giấy phép và ghi công

Kids Launcher được cấp phép theo [GNU GPLv3 hoặc mới hơn][license]. Màn hình danh sách ứng dụng bắt nguồn từ [µLauncher của Josia Pietsch][ulauncher-repo], phát triển từ [Launcher của Finn Glas][original-repo]. Phần mã đó giữ [giấy phép MIT gốc][license-mit]. Bản Việt hóa không thay đổi giấy phép hoặc quyền tác giả.

[server-repo]: https://github.com/dev0x08/kid-phone-server
[upstream]: https://github.com/siesta5787/kids-launcher-mdm
[original-repo]: https://github.com/finnmglas/Launcher
[ulauncher-repo]: https://github.com/jrpie/launcher
[shield-license]: https://img.shields.io/badge/license-GPLv3-007ec6?style=flat
[license]: LICENSE
[license-mit]: LICENSE-MIT-UPSTREAM
