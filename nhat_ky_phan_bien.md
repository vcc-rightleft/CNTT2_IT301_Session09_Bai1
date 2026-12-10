# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Quyết định: **giữ** (giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `remove_all` | Bảng rỗng, khớp ở đầu, ở cuối, hai node khớp liền nhau ở giữa, mọi node đều khớp | `test_em_remove_empty`, `test_em_remove_head`, `test_em_remove_tail`, `test_em_remove_consecutive`, `test_em_remove_all_matching` | Đỏ: `test_em_remove_tail`: `AttributeError: 'NoneType' object has no attribute 'next'`; `test_em_remove_consecutive`: `AssertionError: assert 1 == 2`. Ba test còn lại xanh. | Sửa | Dòng 24 (`prev = prev.next` trong bản gốc) chạy cả khi vừa xóa, làm bỏ sót node hoặc đưa `prev` về `None`. Chuyển dòng này vào nhánh `else` và gán `board.tail = prev` sau vòng lặp. | 5 test xanh; `head`, `tail`, `size` đúng. |
| `count_with_prefix` | Bảng rỗng, khớp ở đầu và cuối, khớp liên tiếp, toàn bộ khớp, không khớp, prefix rỗng | `test_em_count_empty`, `test_em_count_head_tail`, `test_em_count_consecutive_all` | Xanh: cả 3 test đạt. | Giữ | Duyệt đủ các node và kiểm tra `startswith(prefix)`, không thay đổi bảng tin. | 3 test xanh. |
| `oldest` | Bảng rỗng, bảng có một node | `test_em_oldest_empty`, `test_em_oldest_single` | Đỏ: `test_em_oldest_empty`: `AttributeError: 'NoneType' object has no attribute 'value'`. Test một node xanh. | Sửa | Dòng 41 (`return board.tail.value` trong bản gốc) chưa kiểm tra bảng rỗng. Thêm điều kiện `if board.tail is None: return None`. | 2 test xanh. |

## Kết quả kiểm thử

- Trước khi bổ sung test: `4 passed`.
- Sau khi bổ sung 10 test, trước khi sửa mã: `3 failed, 11 passed`.
- Sau khi sửa: `14 passed`.

Kết quả cuối cùng của `python -m pytest -q test_ai_bang_tin.py`: **14 passed**.

## Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai?

Các test ban đầu chưa kiểm tra việc xóa node cuối, hai node khớp liên tiếp ở giữa và gọi `oldest` trên bảng rỗng. Test xanh chỉ chứng minh mã vượt qua những trường hợp đã được kiểm tra, không chứng minh mã đúng với mọi đầu vào.

## Nhật ký sử dụng AI

- Câu lệnh đã gửi: Toàn bộ đề bài IT-301 Session 08 (bao gồm yêu cầu phản biện ba hàm ở Phần C), sau đó gửi file ZIP starter để ChatGPT đọc mã và hỗ trợ kiểm thử.
- Chỗ không đồng ý với mã AI ban đầu và bằng chứng kiểm thử: lời khẳng định rằng các test đều xanh không đủ để kết luận module đúng; 3 test bổ sung thất bại như bảng trên.
- Chỗ em không đồng ý với câu trả lời hỗ trợ của ChatGPT lần này (nếu có): [Sinh viên tự đọc, chạy lại, ghi nhận xét thực tế và bằng chứng; không ghi nhận xét chưa thực hiện.]

Ghi chú: Đây là bản nhật ký dự thảo có hỗ trợ AI. Kết quả kiểm thử được chạy thực tế bởi ChatGPT trên mã trong starter; sinh viên cần tự kiểm tra lại và xác nhận nội dung trước khi nộp.
