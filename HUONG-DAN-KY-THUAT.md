# Hướng dẫn kỹ thuật — Android

Tài liệu tổng quan tiếng Việt cho người duy trì bản Việt hóa. [CLAUDE.md](CLAUDE.md) lưu các ghi chú chi tiết và lịch sử kỹ thuật của dự án gốc, gồm cả các nội dung đã lỗi thời; đối chiếu mã nguồn hiện tại trước khi áp dụng.

## Kiến trúc

- Kotlin, một mô-đun Gradle `app`; minSdk 34, compileSdk và targetSdk 36 theo tài liệu gốc.
- Retrofit và kotlinx.serialization trao đổi JSON dạng snake_case với máy chủ. Giữ nguyên tên trường API, package, ID tài nguyên và khóa lưu trữ.
- `MdmDeviceAdminReceiver` kiểm tra quyền chủ sở hữu thiết bị; `AppEnforcer` áp dụng chính sách; `MdmSyncWorker.performMdmSync()` đồng bộ quy tắc và trạng thái. Các đường đồng bộ dùng chung hàm xử lý.
- `CommandListenerService` nhận tín hiệu thay đổi qua SSE và có cơ chế đồng bộ định kỳ dự phòng. Không coi kết nối mạng là điều kiện bắt buộc để thực thi chính sách đã lưu.
- `AppGroups` xử lý giới hạn nhóm và thời gian sử dụng. `KidModeEnforcer` xử lý lịch và quyết định khóa.
- `OfflineOverride` tách xác minh PIN khỏi thao tác tạm dỡ giới hạn. Không ghi PIN, token hoặc khóa vào nhật ký.
- Các chuỗi giao diện nằm ở `app/src/main/res/values/strings.xml`; khóa kỹ thuật ở `donottranslate.xml`. Không đổi các khóa này khi dịch.
- Tệp Java `LauncherPreferences$Config.java` cấu hình bộ sinh mã truy cập tùy chọn; không chuyển sang Kotlin chỉ để đồng nhất ngôn ngữ lập trình.

## Kiểm thử

Kiểm tra tài nguyên Android, tham số định dạng, biên dịch APK và kiểm thử đơn vị. Trên thiết bị thử nghiệm có sự đồng ý, xác minh đăng ký, lịch, giới hạn nhóm, đồng bộ lại khi mất mạng, mở khóa dự phòng và khả năng gọi khẩn cấp. Dùng dữ liệu thử nghiệm, không thu thập nội dung riêng tư không cần thiết.

## Phạm vi bản dịch

Bản tổng quan này không thay thế toàn bộ tài liệu lịch sử `CLAUDE.md`. Tên thư viện, giao thức, mã lỗi Android, văn bản giấy phép gốc và mã nguồn lập trình được giữ nguyên.
