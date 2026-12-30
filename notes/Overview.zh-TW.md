# 正五邊形四等分，旋轉中心能放在哪裡？

**固定 144° 旋轉和鏡射下的偏心距分類，以及第三圈的 29 個門檻**  
公開討論稿　·　2026 年 12 月 30 日　·　含電腦輔助證明，徵求獨立覆核

## 兩個相差不到千分之一的數

把正五邊形的外接圓半徑設成 1。挑一種顏色，把它的所有碎片黏在同一張透明片上。整張轉 144° 得到第二色，再把兩張一起翻面，得到另兩色。四種顏色要剛好拼滿五邊形，同色可以分散在很多地方。

沿著指定方向，把旋轉中心放在離正中心約 0.181 的地方，會遇到一件奇怪的事。

| 偏心距 $d$ | 結果 | 怎麼知道 |
|---|---|---|
| $(5+\sqrt5)/40=0.1809016994\ldots$ | 可以 | 附有一份精確拼圖，每色用 4,809 個凸格描述 |
| $9/50=0.1800000000\ldots$ | 不行 | 既有的算術必要條件排除這個值 |

把中心往內移一點，連重新設計所有碎片都救不回來。依下文的分類主張，在這兩個數之間還能找到無窮多個可以拼的位置。這篇的問題就是要把這些位置全都寫出來。

**先講證據強度。** 表中的兩個答案各自可以檢查，不需要相信下面的一般分類。無窮多位置的結論用到本文的充分性證明。證明有手寫推導和有限計算兩部分，目前尚未經獨立同行審查或形式化驗證。

![外移至 m = 2 的精確構造示意圖](../images/outward.svg)

## 一行公式

記 $\varphi=(1+\sqrt5)/2$，$z=e^{2\pi i/5}$。五邊形的五個頂點是 $1,z,z^2,z^3,z^4$。把實軸當鏡子，沿著從原點指向 $z$ 的射線移動旋轉中心。精確地說，令

$$
S(x)=\overline{x},\qquad R_d(x)=dz+z^2(x-dz).
$$

要找有限個閉多邊形的聯集 $T$，讓 $T,R_dT,ST,SR_dT$ 內部兩兩不交，聯集等於這個正五邊形。邊界可以共用，$SR_d$ 表示先轉再鏡射。只討論這組動作。

**分類主張。** 對 $d>0$，上述分割存在的充要條件是

$$
\boxed{\displaystyle u=\frac{\varphi-1}{4d}\in\mathbb Z[\varphi],
\qquad u>\frac{\varphi}{2}.}
$$

這裡 $\mathbb Z[\varphi]$ 就是所有 $p+q\varphi$，其中 $p,q$ 是可以一正一負的整數。這個記號把兩件事放在一起。幾何決定你能離中心多遠，算術決定哪些精確的位置能讓所有邊界接上。

### 讀者可以自己檢查的三個推論

1. **有理數很稀少。** 因為 $1/(4d)=\varphi u=q+(p+q)\varphi$，若 $d$ 有理，必須有 $p+q=0$，所以 $1/(4d)$ 是整數。$d=9/50$ 給 $25/18$，當場出局。反過來，取 $u=n(\varphi-1)$，分類主張給出全部有理解 $d=1/(4n)$，$n=2,3,\ldots$。在先前討論的閉區間 $[0.000004,0.1897]$，恰有 62,499 個有理解。
2. **有上確界，沒有最遠解。** 令 $d_*=(3-\sqrt5)/4=0.1909830056\ldots$。碰到它要有 $u=\varphi/2$，這做不到。另一方面，$\mathbb Z[\varphi]$ 可數且稠密。把 $N+1$ 個 $j\varphi$ 的小數部分排進 $N$ 個等寬小格，必有兩個相距小於 $1/N$，兩者的差就給出任意小的正元素。再取整數倍即可逼近任意實數。因此若分類成立，解集的閉包恰為 $[0,d_*]$，其中每個非空開子區間都有可行與不可行位置。正中心本身也不行，因為一般點在五邊形對稱群下的十點軌道無法平均分給四份。
3. **換座標就看得到自相似。** 令 $v=d_*/d-1$。分類把可行集合變成 $(2\mathbb Z[\varphi]-1)\cap(0,\infty)$。$\varphi^3=1+2\varphi$ 及其倒數均在環中，且模 2 都等於 1，所以乘 $\varphi^{-3}$ 把整個集合雙射到自身。這是在 $v$ 座標中的精確縮放。

從 $v=1$ 出發，就得到一串可以不斷往外移的中心

$$
d_m=\frac{d_*}{1+\varphi^{-3m}},\qquad m=0,1,2,\ldots .
$$

| $m$ | 距離近似值 | 具體證據 |
|---:|---:|---|
| 1 | 0.1545084972 | dtq1997 的原作中心 |
| 2 | 0.1809016994 | 附精確座標，每色 4,809 格 |
| 3 | 0.1885031305 | 附精確座標，每色 46,170 格 |
| 4 | 0.1903917213 | 附精確座標，每色 661,886 格 |

表中的格數是描述座標時用的細分數。相鄰同色格可以合併，這些數字不能當成最少碎片數或切線段數。對 $m$ 任意大的存在性，仍要靠一般證明。

## 怎麼把「蓋了奇數次」改成「剛好一次」？

把一個點和它的鏡像摺在一起，當作一個頂點。若 $x$ 和 $R_dx$ 都在五邊形內，就把這兩個鏡像對連一條邊。選這條邊會一次安排 $x,R_dx,Sx,SR_dx$ 四個位置。每個頂點都恰好選到一條邊，正是我們想要的完美匹配。

**第一步，先取得奇數。** 把半個五邊形切成八小片，兩兩配成四對。把它們放在五個方向，按 $p+3q$ 除以 5 的餘數，決定哪個方向該和哪個方向接。兩端之間的路還必須全程留在五邊形內，這件事另有證明。對一般位置，每點作為端點貢獻五次，路在中途每進出一次都加二。重複的邊兩兩抵消後，每點選到的邊數便是奇數。原圖度數至多四，所以只可能是一或三。

**第二步，修掉多餘的兩次。** 先刪去被迫的配對，把一部分鏈縮成點。若某處在再大的鄰域內都修不好，Tutte 定理會迫使一些奇數大小的區域爭搶太少的搭檔。沿路第一次接近某個區域時，可以把前面一點連同它的所有鄰點一併留在區域外。這使得我們只需驗證有這個額外限制的局部割。給邊配上權重後，計數會逼使需要的頂點數每隔七步至少乘上一個大於 1 的常數。但半徑 $r$ 的球至多只有 $K(r+1)^4$ 個點。兩者不可能永遠同時成立，於是存在統一的有限修復半徑。

**第三步，把無窮張圖變回有限張拼圖。** 固定一個偏心距後，把相近、修復時可能互相影響的點分到不同批。有限條直線就能安排這些批次，因為有界步數只產生有限多種剛體運動。每一批同時修復，再反向展開縮併與刪葉。最後按有限個直線判斷選出各格，取閉包補回邊界。這一步解釋了為何所得每一份都可以是有限多邊形聯集。

最值得重查的地方是第一步的路徑是否真的都合法、第二步的局部圖是否涵蓋所有尺度，以及第三步的選擇能否全都靠有限條直線實現。詳見驗證包內的《Pentagon-classification.md》第 2 至 5 節及附錄 A 至 C。

## 六條分界為何都出現在同一張圖？

完整驗證分 A 到 F 六組，E、F 有重疊。原來的四個交界和兩個重疊端點看起來互不相干。後來發現，只要在另一張圖上數三步，就能在同一條階梯上認出全部六個數。

這張輔助圖裡，每個頂點代表一個有足夠邊界空間的五環，兩個五環共用一條格臂就相鄰。把尺度寫作 $b=(\varphi-1)/d=4u$，所以向右走代表旋轉中心往內移。只從恰有五個鄰居的點出發，數最短距離恰好是三的相異頂點，再對起點取最大值 $M_3(b)$。沒有合格起點就記為零。

| 原來的分界 | $b$ 的門檻 | 門檻處的最大值 | 嚴格跨過後 |
|---|---|---:|---:|
| A 與 B | $2+\varphi$ | 5 | 6 |
| B 與 C | $6\varphi-6$ | 6 | 7 |
| C 與 D | $7-2\varphi$ | 7 | 8 |
| D 與 E | $2+2\varphi$ | 35 | 38 |
| F 開始 | $1+3\varphi$ | 45 | 46 |
| E 結束 | $6$ | 47 | 48 |

表裡怎麼突然多了一個 47？因為在重疊區內部還有一道門檻 $14-5\varphi$。這是一個很有用的反向檢查，第三圈看到的變化比分組本身更多。光靠這六次吻合，無法推論當初必須這樣分組、權重表必須更換，或四等分的可行性在此改變。

統一的計算方法是把指定路徑的每一步都投影到五個方向。第 $i$ 個方向所需的最大深度記為 $c_i$，包括起點五個鄰居所需的 $\varphi$。按技術稿的深度單位，這批路可以同時走通恰好等價於

$$
\varphi^3(b-2)>\max_{i\bmod 5}\big(c_i+c_{i-1}+\varphi c_{i+2}\big).
$$

最緊的三個方向中有一對相鄰。對第三圈，每邊只有九種候選深度，所以只要做 $9^2=81$ 組排序。用另一種直接數路徑終點的方法重算，50 個名次的門檻逐一相同。

- 連同五度起點第一次出現，共 29 個跳點，從 $5-\varphi$ 到 $11-3\varphi$。
- 28 個相鄰間距只有 $\varphi^{-3},\varphi^{-4},\varphi^{-5},\varphi^{-6},\varphi^{-7}$，次數依序為 2、5、12、8、1。其他圈是否也有這個現象仍待研究。
- 要保留完整的半徑 $r$ 球，另有簡單的充要條件 $b>2+(3-\varphi)r$，其中 $r$ 為正整數。

詳見[第三圈手稿](Pentagon-third-layer.md)。這一節不必假設偏心距的分類主張成立。六個指定點有直接推導，全部 29 點另附精確程式及表格。

## 文獻回顧與新穎性判讀

### 哪個問題已經被誰解到哪裡？

| 來源 | 已有的結論或方法 | 本文和它的關係 |
|---|---|---|
| dtq1997 的原作與 Lean 工程 [1] | 給出具體拼圖，並證明正多邊形都能四等分。奇數邊情形已使用先求奇度、再修成匹配的途徑 | 本文固定運動，問每一個指定的偏心距是否可行 |
| OpenAI Codex 與 Cinna Davis [2] | 在兩組鏡像、144° 旋轉下，重標後限定中心射線，得到 $a=A+B\varphi\ge\varphi$，$A,B$ 都是偶數。另有四個 $a>2$ 的內移構造 | 本文的必要條件和端點計數源自這裡。本文另附三個 $a<2$ 的外移構造 |
| Libra（yingqi-z20）[3] | 在同一族動作下研究奇數邊形。算術限制對所有參數必要，且在充分大的參數上充分。五邊形可取 $M\ge56\,926$，也討論稠密性及共軛下界 | 最直接的前例。該稿明示沒有求出小於所給充分界的全部參數 |
| cat-state [4] | 研究閉集連通、內部連通與對稱障礙，包括十點軌道的排除 | 這裡允許不連通，無法從本分類推出連通版本 |

**關鍵是把不同文章的單位換成同一套。** 對五邊形，Libra 的 $\rho=z^2$，故中心 $(1+\rho)/(4M)=(\varphi-1)z/(4M)$。與 [2] 及本文對照可得

$$
M_{\rm Libra}=u=\frac{a_{\rm Centers}}{2}=\frac b4 .
$$

這個等式也說明為什麼 $56\,926$ 不能直接拿來和偏心距比較。它是足夠大的放大參數，換回原圖對應很靠近正中心的一段，作者沒有說這個界最佳。

**可提出的新主張。** 若本文證明成立，則 [2] 的必要條件對五邊形已經充分。相對於 [3] 的明列範圍，需要補齊的是

$$
\boxed{\quad u\in\mathbb Z[\varphi],\qquad \varphi/2<u<56\,926 .\quad}
$$

其中有些參數已有個別解。增量在於證明整段的所有候選值都能實現，連任意逼近外側上確界的那些也涵蓋。尚未找到早於本稿、處理同一模型且涵蓋全部這些值的公開證明。這只描述已查到的文獻，不構成優先權保證。

### Cieśla–Sabok 能否直接推出這個結論？

Tomasz Cieśla 與 Marcin Sabok 的 *Measurable Hall’s theorem for actions of abelian groups* [5] 直接處理一個關鍵問題。若在軌道上有足夠的配對，能不能讓所選的分片具有可測性？

定理 2 的假設包含有限生成阿貝爾群的自由保機率測度作用，以及兩個可測、滿足其 $\Gamma$-均勻條件的集合。在這些假設下，幾乎處處的 Hall 條件、幾乎處處的可測等分解、幾乎處處的一般等分解三者等價。推論 3 則在文中指定的標準 Borel 機率空間及自由保測 Borel 作用下，把已經存在的等分解提升為使用可測分片的等分解。

有三個差別會影響這次的結論。

1. **可用的移動。** 該文的 Hall 條件允許某個有限半徑。這裡配對的每一條最終邊都必須對應指定的單步旋轉與鏡射關係。准許多步到達，會改變容許的拼圖。
2. **圖的類型。** 本題雖有阿貝爾平移子群，旋轉和鏡射生成的整個群並不交換。把鏡像摺起來還可能出現五環。把它拆成左右兩份再套二分匹配，仍須證明所得選擇在摺回時彼此相容。
3. **所求分片。** 可測集不保證能用有限條直線描述。本文要證明的是有限多邊形，而且最後連共用邊界也要補齊。

因此 [5] 是理解「從軌道匹配到有規律的分片」的重要前例。這裡用來跨過最後一步的是有界半徑的局部修復和有限直線細分。Grabowski、Máthé、Pikhurko 的可測化圓為方 [6]、Bowen、Kun、Sabok 的超有限圖匹配 [7] 以及 Kastner、Lyons 的 Baire 可測匹配 [8] 分別提供不同的正則性背景。本文沒有把它們當作有限多邊形充分性的黑箱。奇度子圖與完美匹配的基本工具也有明確來源 [9]。

### 第三圈還有多少新意？

未截斷圖的 $1,5,20,50,110,\ldots$ 已見 OEIS A358632 [10]。以相鄰中心位移作為單位，沿路交替加減五次單位根，就得到同一套未截斷的走法。平面上最小容納尺度由至多三項約束決定，也符合 Helly 定理和廣義外接半徑的理論 [11]。用窗口描述哪些局部圖樣能出現，以及研究平均分圈數，也都有先例 [12]。

這裡指定**五邊形窗口、五度起點、第三圈相異終點的最大值**。上述來源沒有列出這個函數的 29 個跳點、28 個間距與六個驗證端點的對應。這是可和全分類分開覆核的第二項候選貢獻。

## 接續閱讀

- [三份外移證書及驗證原理](../examples/README.md)提供完整的第一色座標，只需 Python 標準函式庫。
- [分類證明](../classification/Pentagon-classification.md)說明參數覆蓋、刪葉、縮併及 Tutte 修復。
- [七邊形以後的障礙與九邊形五等分](Polygon-pairing-and-area.md)各有獨立手證。四等分的環條件與舊距離上界合用，在所有奇數 $n\ge7$ 都有反例。
- [各篇索引](README.md)另列解析估計、盧卡斯下界、六條分界與權重表的後續結果。

## 參考文獻與原始資料

1. **dtq1997**，[原題及討論](https://chaoli.club/index.php/12478/0)、[polygon-dissection](https://github.com/dtq1997/polygon-dissection)、[正多邊形四等分定理](https://github.com/dtq1997/polygon-dissection/blob/main/RegularPolygon/Four.lean)、[OddFour 匹配證明](https://github.com/dtq1997/polygon-dissection/blob/main/OddFour/Matching.lean)。
2. **OpenAI Codex 與 [Cinna Davis](https://itsdavis.com/)**，[Four congruent parts of a regular pentagon](https://github.com/1337isnot1337/pentagon-dissection)。特別是 [Centers.md](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md)、[Radii.md](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Radii.md)、[Seventy.md](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Seventy.md)。
3. **Libra（yingqi-z20）**，[《奇数边形四等分的参数谱》](https://github.com/yingqi-z20/congruent-polygon-dissections/blob/main/decidability/%E5%A5%87%E6%95%B0%E8%BE%B9%E5%BD%A2%E5%9B%9B%E7%AD%89%E5%88%86%E7%9A%84%E5%8F%82%E6%95%B0%E8%B0%B1.md)，特別是第 1、6.2、7 節及文末的範圍說明。另見[《镜像四等分的任意旋转中心》](https://github.com/yingqi-z20/congruent-polygon-dissections/blob/main/decidability/%E9%95%9C%E5%83%8F%E5%9B%9B%E7%AD%89%E5%88%86%E7%9A%84%E4%BB%BB%E6%84%8F%E6%97%8B%E8%BD%AC%E4%B8%AD%E5%BF%83.md)、[《四等分的片数上界》](https://github.com/yingqi-z20/congruent-polygon-dissections/blob/main/decidability/%E5%9B%9B%E7%AD%89%E5%88%86%E7%9A%84%E7%89%87%E6%95%B0%E4%B8%8A%E7%95%8C.md)。GitHub 研究稿。
4. **cat-state**，[pent](https://github.com/cat-state/pent)，閉集連通構造及對稱障礙。
5. **Tomasz Cieśla、Marcin Sabok**，[Measurable Hall’s theorem for actions of abelian groups](https://doi.org/10.4171/JEMS/1164)，*Journal of the European Mathematical Society* 24 (2022)，2751–2773。[全文](https://ems.press/content/serial-article-files/32717?nt=1)，尤其定理 2 及推論 3。
6. **Łukasz Grabowski、András Máthé、Oleg Pikhurko**，[Measurable circle squaring](https://doi.org/10.4007/annals.2017.185.2.6)，*Annals of Mathematics* 185 (2017)。
7. **Matthew Bowen、Gábor Kun、Marcin Sabok**，[Perfect matchings in hyperfinite graphings](https://arxiv.org/abs/2106.01988)。
8. **Alexander Kastner、Clark Lyons**，[Baire Measurable Matchings in Non-Amenable Graphs](https://arxiv.org/abs/2310.20047)。
9. **W. T. Tutte**，[The factorization of linear graphs](https://doi.org/10.1112/jlms/s1-22.2.107) (1947)。**Cui、Kano**，[Some results on odd factors of graphs](https://doi.org/10.1002/jgt.3190120305) (1988)。
10. **OEIS**，[A358632](https://oeis.org/A358632)，正五邊形鄰接的未截斷分圈數。
11. **Bryant、Huber、Moulton、Tupper**，[廣義外接半徑與 Helly 性質](https://arxiv.org/abs/2110.13383)。
12. **Koivusalo、Walton**，[切投影集合的圖樣與窗口](https://arxiv.org/abs/1907.13382)。**Baake、Grimm**，[Averaged coordination numbers of planar aperiodic tilings](https://arxiv.org/abs/math-ph/0509038)。
13. **Libra（yingqi-z20）**，[正九邊形五等分研究紀錄](https://github.com/yingqi-z20/congruent-polygon-dissections/blob/main/five/nine/README.md)。

為便於核對網頁變動，三個直接相關的專案另列查閱版本。見 [dtq1997](https://github.com/dtq1997/polygon-dissection/tree/0202e54d3210b34e987e9f8f54eed7ef2aed4c33)、[OpenAI Codex 與 Cinna Davis](https://github.com/1337isnot1337/pentagon-dissection/tree/07c81cb6766727b7646cdd8455f4b54f67afec15)、[Libra](https://github.com/yingqi-z20/congruent-polygon-dissections/tree/ac8c6c5121e1be2c278d9aa60949a3a6766f2dcf)。
