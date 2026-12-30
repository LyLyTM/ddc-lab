# ddc-lab — đọc kỹ abstract Diffusion Caching with Direct Displacement Calibration

Phân tích định lượng bằng số hữu tỉ (`Fraction`) các con số trong abstract
chính thức [arXiv:2612.46935](https://arxiv.org/abs/2612.46935)
(Mingyu Liang, Dingkun Xu, nộp 29/12/2026). Không chạy mô hình gốc; chỉ kiểm
chứng điều các con số đã in hàm ý và điều chúng chưa nói.

## Phương pháp trong abstract

Cache có thể tái tạo đúng displacement của full sampler mà vẫn trượt trạng
thái kế tiếp vì khoảng lệch ban đầu sống sót qua bước nhảy. DDC fit một hệ số
cho mỗi bước nhảy nhiều bước, dùng 24 cặp trajectory mỗi grid, xấp xỉ
displacement từ trạng thái thưa đã ghi tới trạng thái full-sampling kế tiếp.
Trên hai grid Qwen-Image, tại trạng thái student cố định: fit displacement của
teacher tái tạo chuyển động chính xác hơn trong cả 12 so sánh held-out
scene-grid, nhưng DDC đáp gần teacher hơn trong cả 12. Với 11 hoặc 12 lần
đánh giá mô hình, DDC tăng tốc sinh online 2,65–4,06x so với full sampling.
Trên ba benchmark, DDC giữ 317/399 text match của full sampling (phiên âm mù),
so với 256 của cache mạnh nhất trong ba cache được chọn theo retention ở từng
setting.

Abstract không in: tên cache đối thủ và đối tượng so sánh của khẳng định
"chuyển động chính xác hơn", số cảnh/tổng số prompt, phân bố 399 match theo
benchmark, ghép cặp eval–speedup theo setting, phần cứng, chi phí hiệu chuẩn
24 cặp/grid, độ phân tán, ai/cái gì phiên âm mù và tỉ lệ lỗi phiên âm.

## Phát hiện

- **Giữ match**: 317/399 ≈ 79,45% vs 256/399 ≈ 64,16%, chênh 61/399 ≈ 15,29
  điểm, tỉ lệ 317/256 ≈ 1,238x. Nhìn theo phần mất: DDC mất 82, cache mất
  143, DDC cắt 61/143 ≈ 42,7% phần mất.
- **Đối thủ là oracle composite**: 256 là cache mạnh nhất *chọn theo retention
  ở từng setting* — không một cache đơn lẻ nào nhất thiết đạt 256. Đây là mốc
  so sánh mạnh (thiên vị có lợi cho baseline), điểm cộng thật của bài.
- **Speedup không thuần tỉ lệ eval**: 11–12 eval × 2,65–4,06x hàm ý full
  sampling 29,15–48,72 eval, không tổ hợp nào nguyên. Vậy speedup là
  wall-time có overhead, hoặc ghép cặp eval/speedup theo setting không được
  in. Thời gian còn 37,7% (2,65x) tới 24,6% (4,06x); dải rộng 1,532x.
- **12/12 hai lần**: nếu 12 so sánh độc lập, p = 1/4096 mỗi khẳng định.
  Nhưng 12 = cảnh × 2 grid; nếu cân bằng thì chỉ 6 cảnh, đơn vị độc lập là
  cảnh cho p = 1/64. Hai khẳng định 12/12 (chuyển động vs đáp gần) còn cho
  thấy metric displacement và metric trạng thái xếp hạng ngược nhau — đúng
  luận điểm của bài, nhưng đối tượng so sánh của khẳng định đầu không nêu tên.
- **Hiệu chuẩn chưa khấu hao**: speedup là "online generation". Đồ chơi: nếu
  mỗi cặp trong 24 cặp/grid tốn một trajectory full, hòa vốn cần ~38,5 ảnh
  (2,65x) hoặc ~31,8 ảnh (4,06x) mỗi grid trước khi DDC thắng tổng thể.
- **79,45% là tỉ lệ có điều kiện**: mẫu số 399 là match của full sampler,
  không phải tổng prompt. Nếu tổng prompt N = 798 (full khớp nửa), độ chính
  xác text tuyệt đối của DDC là 317/798 ≈ 39,7%. Abstract không cho N.
- **Gộp 3 benchmark che phân bố**: đồ chơi tổng (200, 120, 79), DDC
  (120, 120, 77) thua benchmark đầu trước cache (150, 60, 46) vẫn khớp đúng
  tổng 317 vs 256.

## Chạy

```bash
python3 -m unittest   # 7 test
python3 benchmark.py  # 6 bảng phân tích
```

Thư viện chuẩn thuần, không phụ thuộc ngoài.

## English summary

Exact rational-arithmetic audit of the DDC abstract (arXiv:2612.46935):
317/399 vs 256/399 retained text matches (79.45% vs 64.16%, a 42.7% cut in
lost matches) against an oracle per-setting best-of-three cache; 2.65–4.06x
online speedup at 11–12 evaluations implies a non-integer 29.15–48.72 full
evaluations, so it is wall-time with overhead or unpaired settings; 12/12
held-out wins are p=1/4096 only if independent, but 12 = scenes × 2 grids
suggests ~6 scenes (p=1/64); calibration cost (24 pairs/grid) is excluded
from the online speedup (toy break-even ~32–39 images per grid); and 79.45%
is conditioned on full-sampling matches, not total prompts.
