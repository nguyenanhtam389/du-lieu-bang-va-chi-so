* ==============================================================================
* KHUNG STATA XÂY CHỈ SỐ TỔNG HỢP: min-max, trọng số CV, Sarma (2012), PCA PC1
* Rút từ KLTN-dofile.do (khóa luận 2026, mục 1.1–1.4). Các chương trình dưới đây
* viết lại cho tổng quát; chạy thử từng khối lần đầu.
* ==============================================================================

* ------------------------------------------------------------------------------
* A. Chương trình: chuẩn hóa min-max (đảo chiều nếu chỉ báo nghịch)
*    mmnorm x1 x2, gen(n_) [reverse(x1)]   -> tạo n_x1, n_x2
* ------------------------------------------------------------------------------
capture program drop mmnorm
program define mmnorm
    syntax varlist, GENerate(name) [REVerse(varlist)]
    foreach v of local varlist {
        capture drop `generate'`v'
        quietly summarize `v'
        quietly gen double `generate'`v' = (`v' - r(min)) / (r(max) - r(min))
        local isrev : list v in reverse
        if `isrev' quietly replace `generate'`v' = 1 - `generate'`v'
    }
end

* ------------------------------------------------------------------------------
* B. Chương trình: chỉ số Sarma từ các biến ĐÃ chuẩn hóa [0;1]
*    sarmaidx n_x1 n_x2 n_x3, weights(0.2 0.5 0.3) gen(idx)
*    Không ghi weights() -> trọng số bằng nhau.
* ------------------------------------------------------------------------------
capture program drop sarmaidx
program define sarmaidx
    syntax varlist, GENerate(name) [Weights(numlist)]
    local K : word count `varlist'
    if "`weights'" == "" {
        forvalues k = 1/`K' {
            local weights "`weights' `=1/`K''"
        }
    }
    if `: word count `weights'' != `K' {
        di as error "Số trọng số khác số biến"
        exit 198
    }
    tempvar s1 s2
    quietly gen double `s1' = 0
    quietly gen double `s2' = 0
    local W2 = 0
    forvalues k = 1/`K' {
        local v : word `k' of `varlist'
        local w : word `k' of `weights'
        quietly replace `s1' = `s1' + (`w' * `v')^2
        quietly replace `s2' = `s2' + (`w' - `w' * `v')^2
        local W2 = `W2' + `w'^2
    }
    capture drop `generate'
    quietly gen double `generate' = 0.5 * (sqrt(`s1') / sqrt(`W2') + 1 - sqrt(`s2') / sqrt(`W2'))
    summarize `generate'
end

* ------------------------------------------------------------------------------
* C. Chương trình: trọng số CV trên giá trị gốc (chỉ báo dương)
*    cvweights x1 x2 x3   -> trả r(w) là chuỗi trọng số
* ------------------------------------------------------------------------------
capture program drop cvweights
program define cvweights, rclass
    syntax varlist
    local sum = 0
    foreach v of local varlist {
        quietly summarize `v'
        if r(min) < 0 di as error "Cảnh báo: `v' có giá trị âm; CV không có nghĩa"
        if abs(r(mean)) < 0.05 * r(sd) di as error "Cảnh báo: `v' có trung bình gần 0; không dùng CV"
        local cv_`v' = r(sd) / r(mean)
        local sum = `sum' + `cv_`v''
    }
    local w ""
    foreach v of local varlist {
        local wv = `cv_`v'' / `sum'
        local w "`w' `wv'"
        di as txt "  w(`v') = " as res %6.4f `wv'
    }
    return local w "`w'"
end

* ------------------------------------------------------------------------------
* D. Chương trình: chỉ số PCA PC1, trung bình có trọng số trên chỉ báo có dữ liệu,
*    mẫu số là tổng |trọng số|. Dấu neo theo anchor() hoặc theo tổng hệ số tải dương.
*    pcascore z_x1 z_x2 z_x3, gen(INF) [anchor(z_x1)]
*    (biến đầu vào nên là z-score; tạo bằng egen z_x = std(x))
* ------------------------------------------------------------------------------
capture program drop pcascore
program define pcascore
    syntax varlist, GENerate(name) [ANCHOR(varname)]
    pca `varlist', components(1)
    matrix L = e(L)
    local sgn = 1
    local k = 0
    local sumL = 0
    foreach v of local varlist {
        local ++k
        local sumL = `sumL' + L[`k', 1]
        if "`v'" == "`anchor'" local la = L[`k', 1]
    }
    if "`anchor'" != "" {
        if `la' < 0 local sgn = -1
    }
    else if `sumL' < 0 local sgn = -1
    tempvar num den
    quietly gen double `num' = 0
    quietly gen double `den' = 0
    local k = 0
    foreach v of local varlist {
        local ++k
        local w = `sgn' * L[`k', 1]
        di as txt "   trọng số `v' = " as res %7.3f `w'
        quietly replace `num' = `num' + `w' * `v' if !missing(`v')
        quietly replace `den' = `den' + abs(`w') if !missing(`v')
    }
    capture drop `generate'
    quietly gen double `generate' = `num' / `den' if `den' > 0
end

* ------------------------------------------------------------------------------
* E. VÍ DỤ (khóa luận 2026): ENS, TINF, AGINF, biến tương tác
* ------------------------------------------------------------------------------
/*
* ENS: 5 chỉ báo; ENS1-3 nghịch; trọng số CV trên giá trị gốc; gộp Sarma
cvweights EnS1 EnS2 EnS3 EnS4s EnS5
local wENS "`r(w)'"
mmnorm EnS1 EnS2 EnS3 EnS4s EnS5, gen(n_) reverse(EnS1 EnS2 EnS3)
sarmaidx n_EnS1 n_EnS2 n_EnS3 n_EnS4s n_EnS5, weights(`wENS') gen(ens)

* TINF: log, z-score, PCA PC1
foreach v in T1 T2 T3 {
    gen double ln`v' = ln(`v')
    egen double z_ln`v' = std(ln`v')
}
pcascore z_lnT1 z_lnT2 z_lnT3, gen(tinf)

* EINF: neo dấu theo tỷ trọng tái tạo
* pcascore z_lnPEG_f z_REC_f z_lnER_f z_FFC_f z_QM_f, gen(einf) anchor(z_REC_f)

* AGINF: min-max ba thành phần, trọng số bằng nhau, Sarma
mmnorm tinf ictinf einf, gen(n_)
sarmaidx n_tinf n_ictinf n_einf, gen(aginf)

* Biến tương tác: tạo lại từ đúng chỉ số đang dùng rồi kiểm tra
gen double mod = ens * aginf
summarize ens aginf mod
assert abs(mod - ens * aginf) < 1e-10 if !missing(mod)
*/
