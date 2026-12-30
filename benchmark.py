"""In các bảng phân tích DDC từ số liệu abstract arXiv:2612.46935."""
from fractions import Fraction as F
import ddc_lab as d


def pct(x):
    return f"{float(x) * 100:.2f}%"


r = d.retention()
print("== Giữ text match (317/399 vs 256/399) ==")
print(f"DDC {pct(r['ddc'])} | cache mạnh nhất {pct(r['cache'])} | "
      f"chênh {float(r['gap_points']) * 100:.2f} điểm | tỉ lệ {float(r['ratio']):.4f}x")
print(f"Mất match: DDC {r['ddc_lost']} vs cache {r['cache_lost']} "
      f"-> cắt {pct(r['loss_cut'])} phần mất")

s = d.speedup_reading()
print("\n== Speedup 2,65-4,06x với 11-12 eval ==")
for sp, tl, sv in zip(d.SPEEDUP, s["time_left"], s["saved"]):
    print(f"{float(sp):.2f}x -> thời gian còn {pct(tl)}, tiết kiệm {pct(sv)}")
print(f"Dải rộng {float(s['range_ratio']):.3f}x đầu trên/đầu dưới")
print("Eval full hàm ý nếu thuần tỉ lệ eval:",
      {f"{e}eval/{float(sp)}x": float(v) for (e, sp), v in s["implied_full_evals"].items()},
      "(không nguyên nào -> wall-time/overhead hoặc ghép setting không in)")

st = d.sign_test()
print("\n== 12/12 held-out ==")
print(f"Độc lập: p={st['p_independent_12']} | nếu đơn vị là cảnh "
      f"({st['scenes_if_balanced']} cảnh x 2 grid): p={st['p_if_scene_is_unit']}")

print("\n== Hòa vốn hiệu chuẩn 24 cặp/grid (đồ chơi, 1 cặp = 1 trajectory full) ==")
for sp, n in d.calibration_amortization().items():
    print(f"speedup {float(sp):.2f}x -> hòa vốn sau {float(n):.1f} ảnh/grid")

print("\n== Độ chính xác tuyệt đối theo tổng prompt N (không in) ==")
for n in (399, 500, 798, 1000):
    a = d.absolute_accuracy(n)
    print(f"N={n}: full {pct(a['full'])}, DDC {pct(a['ddc'])}, cache {pct(a['cache'])}")

t = d.pooled_hides_distribution()
print("\n== Gộp 3 benchmark che phân bố (đồ chơi khớp tổng) ==")
print(f"Tổng/benchmark đồ chơi {t['totals']}: DDC {t['ddc']} vs cache {t['cache']} "
      "- DDC thua benchmark đầu vẫn khớp 317 vs 256")
