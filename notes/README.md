# 研究索引

[首頁](../README.md) · [中文導讀與文獻](Overview.zh-TW.md) · [驗證紀錄](../VERIFY.md)

這些筆記按問題整理。早期文章保留當時能證明的範圍，下列索引標出後續改進。除特別說明，外接圓半徑為 1，$\tau=\varphi-1$，$a=\tau/(2d)$，$b=2a$，$u=b/4$。因此 $b$ 增加代表中心向內移。各篇的 $d_0$、$M$ 在本篇內定義，跨篇請用公式對照。

## 1　指定偏心距能不能拼？

- [外移三例](../examples/README.md)附精確座標。首例可先看[向量圖](../images/outward.svg)。另有[五個有理偏心距](../classification/examples/verify.py) $d=1/(4n)$，$n=3,\ldots,7$。
- [主證明稿](../classification/Pentagon-classification.md)涵蓋固定姿態的必要條件、候選充分性證明、有限驗證範圍與全域修復。
- [五重旋轉閉合](Pentagon-ring-proof.md)從兩條共端路徑推回外側上界。等號仍須用算術排除。[核對程式](pentagon_ring.py)
- [Lucas 數列](Lucas.md)研究從原作位置稍微向外移時的線段數下界。[整數取整驗算](lucas.py)
- [三種複雜度](Pentagon-cut-bounds.md)比較強制推論輪數、內部線段數和產生直線的運動次數。第 6 節的構造上界有附加前提。[核對程式](pentagon_cut_check.py)

## 2　不靠大規模列舉能到哪裡？

[解析路線](Pentagon-analytic.md)分開處理奇度與修復。[零特徵值](Pentagon-zero-modes.md)比較幾何圖與改接後的圖。[角落分析](Pentagon-corners.md)、[五環接合](Pentagon-junctions.md)和[黃金比平方](Pentagon-phi2.md)依序擴大手算的適用範圍。最後一篇對 $a\ge\varphi^2$ 提出

$$
o_f(X-Z)\le (1-4/1159)\lvert Z\rvert .
$$

$X$ 是該文指定的化簡圖，$Z$ 是任意有限刪點集，$o_f$ 只數有限奇分量。這些稿件未經獨立審閱。外側 $\varphi<a<\varphi^2$ 的全分類仍依賴電腦輔助部分。

## 3　六個分界為何落在同一條階梯上？

| 問題 | 文稿 | 可檢查的範圍 |
|---|---|---|
| C 和 D 之間變了什麼？ | [$7-2\varphi$](Pentagon-7minus2phi.md) | 兩側的局部接法 |
| 能否用一個量看見六個端點？ | [第三圈的 29 個門檻](Pentagon-third-layer.md) | [兩套公式](Pentagon-third-layer.py)給出相同的 50 個名次 |
| 原配權資料在哪些位置缺項？ | [六個接觸](Pentagon-six-contacts.md) | [查原始型別](../checks/six-contacts/check_contacts.py)，另含第 47 級 |
| 為什麼挑這條四步路？ | [四步路徑](Pentagon-four-steps.md) | 從幾何與五環推導 |
| 再看幾步足夠？ | [較遠的鄰域](Pentagon-far.md) | [局部與完整區間檢查](../checks/far/README.md) |

六個指定端點是第三圈極值的跳點。額外的第 47 級位於 E、F 重疊區。這些觀察無法推出驗證必須拆成六區，亦無法推出四等分的可行性在此改變。

## 4　為什麼 43 會變成 7？

化簡圖中的度數記為 $g$。對中心點 $v$，取

$$
T(v)=\sum_{u\sim v}\sum_{t\sim u}g(t)^2,\qquad
J(v)=\sum_{u\sim v}\left(\sum_{t\sim u}g(t)\right)^2 .
$$

$T$ 攤平兩步走法，$J$ 保留第一步的分組。下表的模數用於邊兩端的 $J$ 和，另保留兩端的 $T$ 無序對。結論限制於指定權重模型與割條件。

| 固定哪些選擇 | 結果 | 依據 |
|---|---|---|
| 忽略分組、只讀兩層度數 | 兩個尺度聯立便迫使負權 | [分支平方](Pentagon-branch.md)和[驗證器](../checks/branch/README.md) |
| 共表、最小化需要細分的 $T$ 邊型數 | $18\le s_*\le59$，確切最小值未知 | [共表稿](../weights/shared/Pentagon-shared.md) |
| 必須重現指定的 59 型例外表 | 最小模數 43 | [固定表檢查](../weights/mod7/README.md) |
| 全部尺度可重新配一張表 | 最小模數 7，這張表拆分 1,288 型 | [共表模數](../weights/mod7/README.md) |
| 六區各自配表，採同一模數 | 最小模數 5。只要 D、F 共表就回到 7 | [D、F 四尺度障礙](../weights/DF/Pentagon-DF.md) |

## 5　換成其他正多邊形

[奇數邊形的中心必要條件](Odd-polygon-centers.md)採用最大步數旋轉與鏡射。接著的[兩個手算證明](Polygon-pairing-and-area.md)可以單獨讀。

- 對每個奇數 $n\ge7$，舊距離與數環條件合用仍有無窮多個反例。新上界是 $d\le\cos(\pi/n)\sin(\pi/(2n))$，界內的充分性與等號問題仍待研究。
- 正九邊形五等分在文中限定的四個姿態下，平移前一定有至少 $4/45$ 的總面積重疊，因此可推出內部線段數隨逆位移增長的必要下界。第五份仍須與其餘各份全等。

![正七邊形的六對五障礙](../images/Heptagon-pairing.png)
