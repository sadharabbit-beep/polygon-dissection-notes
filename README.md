# How far can the pivot move? · 正五邊形四等分的旋轉中心

**Three exact outward constructions and a proposed classification for a fixed 144° rotation and reflection.**  
[Check one construction](examples/README.md) · [中文導讀與文獻](notes/Overview.zh-TW.md) · [完整證明稿](classification/Pentagon-classification.md) · [重現步驟](VERIFY.md) · [研究索引](notes/README.md)

A pivot at $d=(5+\sqrt5)/40\approx 0.1809016994$ works. Move it slightly inward to $d=0.18$ and no solution exists in this model. These two statements can each be checked independently of the proposed classification.

![Four congruent copies for the first outward pivot](images/outward.svg)

*The first outward example. Each color is one entire part, which may be disconnected. The image is illustrative. The exact data are in [m2.json](examples/m2.json).*

## Try the smallest example

Use Python 3.10+ from the repository root. No dependencies or network access are required.

```sh
python -B examples/verify.py 2
```

The checker constructs all four copies from 4,809 convex cells of one color, checks convexity and area, and cancels the directed boundaries exactly. We also ran an [existing analyzer](examples/README.md) locally. It counted **629 interior regions per color and 3,284 interior segments**. This project studies the pivot. We make no claim of minimizing the number of cuts.

## The model and the claim

Put $z=e^{2\pi i/5}$, $\varphi=(1+\sqrt5)/2$, and $\tau=\varphi-1$. The regular pentagon has vertices $z^j$. For $d>0$, set

$$
R_d(x)=dz+z^2(x-dz),\qquad S(x)=\overline x .
$$

We require $T,R_dT,ST,SR_dT$ to cover the pentagon with disjoint interiors. Each part is a finite union of closed polygons. The [computer-assisted draft](classification/Pentagon-classification.md) proposes the following equivalence for precisely these isometries.

$$
\boxed{\quad d\text{ is feasible}\quad\Longleftrightarrow\quad
u=\frac{\tau}{4d}\in\mathbb Z[\varphi]\quad\text{and}\quad u>\frac{\varphi}{2}.\quad}
$$

The necessity comes from the [center restrictions of OpenAI Codex and Cinna Davis](https://github.com/1337isnot1337/pentagon-dissection/blob/07c81cb6766727b7646cdd8455f4b54f67afec15/Centers.md). For instance, a rational $d$ requires $1/(4d)=\varphi u$ to be an integer. For $d=9/50$ the value is $25/18$.

The proposed converse is the main point for review. It would give a countable dense set in $(0,(3-\sqrt5)/4)$, with an unattained supremum. It builds on [dtq1997's matching argument](https://github.com/dtq1997/polygon-dissection/tree/0202e54d3210b34e987e9f8f54eed7ef2aed4c33/OddFour) and should be compared with [Libra's sufficient range for large parameters](https://github.com/yingqi-z20/congruent-polygon-dissections/blob/ac8c6c5121e1be2c278d9aa60949a3a6766f2dcf/decidability/奇数边形四等分的参数谱.md). In the three notations $M_{\mathrm{Libra}}=u=a_{\mathrm{Centers}}/2=b/4$.

**Review status.** The finite checks have been rerun. They require a mathematical argument to cover all scales, repair odd degrees uniformly, and obtain finitely many polygonal cells. See Sections 2.4, 4, 5 and Appendices B–C of the draft. There is no claim of independent peer review, Lean verification of this classification or priority. This repository was prepared with assistance from OpenAI Codex, including derivations, programs and checks.

## 中文摘要

把四份的擺法固定後，旋轉中心離原點多遠，仍能四等分？原作的距離約為 $0.1545085$。沿同一條射線往外走，本庫給出三份能各自驗算的構造。

| 距離 $d$ | 每色凸單元 | 驗算方式 |
|---:|---:|---|
| 0.1809016994… | 4,809 | `python -B examples/verify.py 2` |
| 0.1885031305… | 46,170 | `python -B examples/verify.py 3` |
| 0.1903917213… | 661,886 | `python -B examples/verify.py 4` |

完整分類的證明分成三步。把鏡像點摺在一起，先找出每點度數皆奇的選邊。再利用 Tutte 定理和局部割估計，把度數從奇數修到一。最後要證明所有修復都能用有限條直線安排，才能得到有限多邊形拼圖。這也是最需要外部覆核的部分。

| 想看什麼 | 從這裡開始 |
|---|---|
| 從 $0.18$ 與 $0.1809016994\ldots$ 看算術障礙 | [中文導讀及文獻比對](notes/Overview.zh-TW.md) |
| 只用紙筆看七邊形為什麼出現六搶五 | [奇數邊形反例與九邊形的條件式下界](notes/Polygon-pairing-and-area.md) |
| 了解六組驗證分界與第三圈的 29 個門檻 | [第三圈極值](notes/Pentagon-third-layer.md)與[四步路徑](notes/Pentagon-four-steps.md) |
| 分清固定表的 43、共表的 7、分區的 5 | [配權模型與最小模數](weights/DF/Pentagon-DF.md) |
| 檢查分類證明哪一段可能有漏洞 | [重現及審閱清單](VERIFY.md) |

本庫以幾何研究為範圍。四等分允許不連通，每份的全部碎片一起移動。七邊形以上的反例限定於指定旋轉與鏡射。正九邊形五等分僅有指定擺法的必要下界，存在性仍待解決。
