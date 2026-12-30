"""Phân tích định lượng abstract DDC (arXiv:2612.46935) bằng số hữu tỉ.

Chỉ dùng số liệu in trong abstract chính thức; không chạy mô hình gốc.
Mọi tỉ lệ là Fraction để kiểm chứng chính xác.
"""
from fractions import Fraction as F

# Số liệu gốc từ abstract (nộp 29/12/2026)
PAIRS_PER_GRID = 24
GRIDS = 2
HELD_OUT = 12            # scene-grid comparisons, thắng 12/12 (hai khẳng định)
EVALS = (11, 12)
SPEEDUP = (F(265, 100), F(406, 100))   # 2.65x .. 4.06x vs full sampling
BENCHMARKS = 3
FULL_MATCHES = 399
DDC_RETAINED = 317
BEST_CACHE_RETAINED = 256  # mạnh nhất trong 3 cache, chọn theo retention từng setting


def retention():
    """Tỉ lệ giữ text match: DDC vs cache mạnh nhất (oracle theo setting)."""
    ddc = F(DDC_RETAINED, FULL_MATCHES)
    cache = F(BEST_CACHE_RETAINED, FULL_MATCHES)
    return {
        "ddc": ddc, "cache": cache,
        "gap_points": ddc - cache,                    # 61/399
        "ratio": F(DDC_RETAINED, BEST_CACHE_RETAINED),
        "ddc_lost": FULL_MATCHES - DDC_RETAINED,      # 82
        "cache_lost": FULL_MATCHES - BEST_CACHE_RETAINED,  # 143
        "loss_cut": F(FULL_MATCHES - DDC_RETAINED and
                      (FULL_MATCHES - BEST_CACHE_RETAINED) - (FULL_MATCHES - DDC_RETAINED),
                      FULL_MATCHES - BEST_CACHE_RETAINED),  # 61/143
    }


def speedup_reading():
    """Speedup -> thời gian còn lại, tiết kiệm, và số eval full hàm ý."""
    lo, hi = SPEEDUP
    return {
        "time_left": (1 / lo, 1 / hi),          # 20/53 .. 50/203
        "saved": (1 - 1 / lo, 1 - 1 / hi),
        "range_ratio": hi / lo,                  # đầu trên/đầu dưới
        # Nếu speedup thuần tỉ lệ số eval: eval_full = eval_ddc * speedup.
        # Mọi tổ hợp đều không nguyên -> speedup là wall-time có overhead,
        # hoặc ghép cặp eval/speedup theo setting không được in.
        "implied_full_evals": {(e, s): e * s for e in EVALS for s in SPEEDUP},
    }


def sign_test():
    """12/12 thắng: xác suất đồng xu nếu độc lập; nhưng 12 = cảnh x 2 grid."""
    scenes_if_balanced = HELD_OUT // GRIDS       # 6 cảnh nếu cân bằng
    return {
        "p_independent_12": F(1, 2) ** HELD_OUT,         # 1/4096
        "scenes_if_balanced": scenes_if_balanced,
        "p_if_scene_is_unit": F(1, 2) ** scenes_if_balanced,  # 1/64
    }


def calibration_amortization(full_traj_cost=F(1)):
    """Hòa vốn hiệu chuẩn (đồ chơi): 24 cặp/grid, nếu mỗi cặp tốn 1 trajectory
    full thì cần n ảnh sao cho n*(1-1/s) >= 24. Abstract không cho chi phí
    hiệu chuẩn và speedup chỉ là 'online generation'."""
    return {s: PAIRS_PER_GRID * full_traj_cost / (1 - 1 / s) for s in SPEEDUP}


def absolute_accuracy(total_prompts):
    """317/399 có điều kiện trên match của full sampler; độ chính xác tuyệt
    đối cần tổng số prompt N không in: DDC = 317/N, full = 399/N."""
    return {"ddc": F(DDC_RETAINED, total_prompts),
            "full": F(FULL_MATCHES, total_prompts),
            "cache": F(BEST_CACHE_RETAINED, total_prompts)}


def pooled_hides_distribution():
    """399 gộp 3 benchmark (trung bình 133): đồ chơi DDC thua 1 benchmark
    vẫn khớp tổng 317 vs 256."""
    # Tổng match từng benchmark không in; đồ chơi tổng (200,120,79):
    # DDC thua benchmark đầu 120<150 nhưng thắng gộp 317 vs 256.
    totals = (200, 120, 79)
    ddc = (120, 120, 77)
    cache = (150, 60, 46)
    assert sum(totals) == FULL_MATCHES
    assert sum(ddc) == DDC_RETAINED and sum(cache) == BEST_CACHE_RETAINED
    assert all(x <= t for x, t in zip(ddc + cache, totals + totals))
    return {"ddc": ddc, "cache": cache, "totals": totals}
