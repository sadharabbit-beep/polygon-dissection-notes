# 第四輪三角形與正五邊形的配對障礙

**結論。** 固定下述四種姿態，令 $\varphi=(1+\sqrt5)/2$，$\tau=\varphi^{-1}$，令

$$
d_*=\frac1{2\varphi^2}=\frac{3-\sqrt5}{4},\qquad
d_u=\frac1{3\varphi}.
$$

在 $d_*<d\le d_u$，只要第四輪三角形有正面積，就能從它的位置推出四等分無解。整個論證不輸入原作的 22 點或 26 點，也不輸入任何切割模板。

- 在開區間內，可沿著第四輪三角形中一個點的配對關係，直接逼出兩個點搶同一個搭檔。
- 另有一種統一選點法，把三角形移到鏡射軸附近，在它和鏡像之間取一小塊。這種選法連右端點都適用。
- 額外用到的推理是兩條路共用首尾，加上五次旋轉閉合。單看第四輪已鎖定的四塊，兩對配對本身相容。

![第四輪三角形、鏡射軸附近的空隙與兩條共用首尾的路](../images/Pentagon-ring.png)

## 一　四種移動

令 $z=e^{2\pi i/5}$，$h=\varphi/2$，$s=\sin(\pi/5)$。正五邊形 $P$ 的五個頂點為 $z^j$。原問題要求 $T,R_dT,ST,SR_dT$ 四份覆蓋 $P$ 且內部不重疊。$S$ 是實軸鏡射，$R_d$ 是繞 $dz$ 旋轉 $144^\circ$。允許各份為有限多個閉多邊形的聯集，邊界可共用。

把圖放大 $a=\tau/(2d)$ 倍，在 $aP$ 中記

$$
Sx=\bar x,\quad R x=z^2(x-is),\quad B=R^{-1},\quad
C=SRS,\quad D=C^{-1}=SBS.
$$

本文複合從右往左讀，$BDq$ 表示先做 $D$ 再做 $B$。$R^5=B^5=C^5=D^5=I$。

將 $T$ 和 $RT$ 配在一起，鏡像兩份也彼此配對。於是每個一般點 $x$ 必須從 $Rx,Bx,Cx,Dx$ 中選一個搭檔，對方必須以逆移動配回來。這是必要條件。本證明只取開區域中的一般點，可避開切割邊界及有限多個變換的邊界原像，也可避開不同移動偶然重合的點。

用五條邊的座標記錄位置，下標模 5。

$$
H_i(x)=\frac{ah+\Re(z^{-i}x)}{s^2},\qquad
f=(0,\varphi,1,-1,-\varphi).
$$

五個 $H_i$ 全正恰為內部。直接代入可得

$$
H_i(Rx)=H_{i-2}(x)-f_{i-2},\quad
H_i(Bx)=H_{i+2}(x)+f_i,\quad
H_i(Sx)=H_{-i}(x).
$$

對內部點，搭檔仍在內部的充要條件如下，表中 $H_i$ 都在出發點取值。

| 移動 | 必須同時成立 |
|---|---|
| $R$ | $H_1>\varphi,\ H_2>1$ |
| $B$ | $H_1>\varphi,\ H_0>1$ |
| $C$ | $H_4>\varphi,\ H_3>1$ |
| $D$ | $H_4>\varphi,\ H_0>1$ |

## 二　第四輪的三角形怎麼出現

把每輪所有只剩一個搭檔的點及其搭檔同時鎖定。沿用前次同步傳播算出的第四輪三角形之一

$$
Q=\{H_0<1+2\varphi,\ H_1>1,\ H_2<\varphi\}.
$$

另三塊是 $SQ,CQ,SCQ$。對 $q\in Q$ 定義

$$
\xi=1+2\varphi-H_0(q),\qquad
\eta=\varphi-H_2(q),\qquad
\gamma=\tau(H_1(q)-1).
$$

三個參數全正。由 $H_0+H_2-\tau H_1=2a\varphi=1/d$，

$$
\boxed{\xi+\eta+\gamma=L=2\varphi^2-1/d}.
$$

因此第四輪首次有正面積的條件是 $L>0$。以下只需要 $0<L\le M=2-\varphi$，恰為 $d_*<d\le d_u$。完整座標為

$$
H(q)=(1+2\varphi-\xi,\ 1+\varphi\gamma,\ \varphi-\eta,\
2+2\varphi-\xi-\varphi\eta-\varphi^2\gamma,\
2+3\varphi-\varphi\xi-\eta-\varphi^2\gamma).
$$

代入第一節的表，便能重建下面四步。中欄是刪除之前的所有選項。

| 步驟與出發點 | 可用移動 | 依序被迫占用的搭檔 |
|---|---|---|
| 1　$DB^2C^2q$ | $C$ | $B^2C^2q$ |
| 2　$BC^2q$ | $R,B$ | $C^2q$ |
| 3　$D^2q$ | $C,D$ | $Dq$ |
| 4　$q$ | $C,D$ | $Cq$ |

例如 $D^3q=C^2q$ 已在第二步被占用，故第三步只能用 $Dq$。這條鏈就足以做下文的推論，不需要重做所有輪次的分類。

**為什麼要看 $w=BDq$？** 第三步已經占了 $Dq$。沿著另一種配對往回走一步，$R w=Dq$。假如能排除 $w$ 的其餘三個選項，就能證明 $w$ 與 $D^2q$ 同時需要 $Dq$。這是從三角形找矛盾的起點。

## 三　兩條路為什麼能鎖死中間位置

令 $G=DR$。由第一節的公式可得

$$
Gx=-h+z^{-1}(x+h),\quad G^5=I,\quad SGS=G^{-1},\quad CG=R.
$$

這是一個繞 $-h$ 旋轉 $-72^\circ$ 的動作。對 $y$ 定義 $c_j=H_0(G^j y)$，設

$$
K=\{y:1<c_j<\varphi,\quad j=0,\ldots,4\}.
$$

顯然 $GK=SK=K$，故 $J=RK=CK$。這解釋圖中兩條路如何共用首尾。由 $G$ 的座標公式可直接驗得

$$
H(y)=(c_0,c_1+\varphi,c_2+1+2\varphi,c_3+1+2\varphi,c_4+\varphi).
$$

對每個 $y\in K$ 考慮兩條路

$$
\begin{array}{ccccccccc}
y&\to&By&\to&B^2y&\to&B^3y&\to&Ry,\\
y&\to&Dy&\to&D^2y&\to&D^3y&\to&Cy .
\end{array}
$$

注意 $Ry$ 與 $Cy$ 一般是不同的點，**共用的是終點區域**。下面的五次閉合會處理這個差別。

綠路的 1、3 號點都有 $R,B$ 兩個選項。確實，$By$ 的 $(H_0,H_1,H_2)$ 為 $(c_2+1+2\varphi,c_3+1+3\varphi,c_4+1+\varphi)$，$B^3y$ 的前三項為 $(c_1+1,c_2+3\varphi,c_3+2+2\varphi)$，其餘座標也為正。又

$$
H_4(By)=c_1<\varphi,\qquad H_4(B^3y)=c_0-1<\varphi.
$$

所以這兩點只能用綠路的相鄰位置。鏡射後，藍路的 1、3 號點也只能用藍路的相鄰位置。

**逐點證明。** 配對使用 $R,B$ 時令 $g(x)=1$，使用 $C,D$ 時令 $g(x)=0$。綠路的 1、3 號點不能同時占用唯一的 2 號點，因此至少要用到一個綠色端點。藍路同理。於是

$$
g(y)+g(Ry)\ge1,\qquad g(y)+g(Cy)\le1 .
$$

第二式用在 $Gy$，由 $CGy=Ry$ 得

$$
g(y)\ \ge\ 1-g(Ry)\ \ge\ g(Gy).
$$

繞五次必回來，故

$$
g(y)\ge g(Gy)\ge g(G^2y)\ge g(G^3y)\ge g(G^4y)\ge g(y).
$$

每個不等號都只能取等號。綠路兩個端點恰有一個是綠的，1、3 號點就必須占用 2 號點。藍路亦然。得到

$$
\boxed{g(B^2y)=1,\qquad g(D^2y)=0\qquad(y\in K\text{ 為一般點}).}
$$

**等價的面積讀法。** $BK,B^3K$ 的 $H_4$ 分別落在 $(1,\varphi)$ 和 $(0,\tau)$，又都有 $H_1>\varphi$。藍路兩塊交換 $H_1,H_4$，所以四塊需求互不相交。它們的搭檔都在 $K,J,B^2K,D^2K$ 內。需求面積共 $4|K|$，供給至多 $4|K|$，配對又保面積且不能重複。若有配對，這四塊供給必須用盡，不能再供給外面一塊正面積的需求。各區都允許任意分切。

## 四　把兩個難排除的搭檔送入 2 號區

以下把 $H_i(w)$ 簡寫作 $h_i$。先考慮滿足以下界線的一般點 $w$。

$$
\begin{aligned}
3&<h_0<2\varphi,\\
2\varphi&<h_1<3\varphi-1,\qquad 2\varphi<h_4<2+\varphi,\\
2+\varphi&<h_2,h_3<1+2\varphi .
\end{aligned}\tag{1}
$$

取 $y=C^2Bw$，這是從 $Bw$ 沿藍路倒退兩步。代入第一節公式得

$$
(c_0,c_1,c_2,c_3,c_4)=
(h_1+1-2\varphi,\ h_2-1-\varphi,\ h_3-1-\varphi,\
h_4+1-2\varphi,\ h_0-2).
$$

所以 $y\in K$。再由 $G^3 C^2 B=R^2 D$，有

$$
Bw=D^2y,\qquad Dw=B^2G^3y .
$$

第一點必配藍色，無法用綠色的 $R$ 回到 $w$。第二點必配綠色，無法用藍色的 $C$ 回到 $w$。於是 $w$ 的 $B,D$ 兩個選項被排除。

剩下的 $R,C$ 只需短鏈即可處理。設 $u=DRw$，$v=BDu$，則

$$
\begin{aligned}
H(u)&=(h_1-\varphi,h_2-1-\varphi,h_3,h_4+1+\varphi,h_0+\varphi),\\
H(v)&=(h_1-1-\varphi,h_2,h_3+1+\varphi,h_4+\varphi,h_0-\varphi).
\end{aligned}
$$

若另有 $h_1<2+\varphi$，則 $u$ 只能用 $C,D$，而 $v$ 只能用 $R$。所以 $v$ 先占 $Rv=Du$，再由 $u$ 占 $Cu=Rw$，排除 $w$ 的 $R$ 選項。

鏡射同一段短鏈，因 $h_4<2+\varphi$，必能排除 $w$ 的 $C$ 選項。這一步只用到鏡射後的 $u,v$ 座標，不要求原來的 $h_1<2+\varphi$。

## 五　直接在第四輪選點

先設 $0<L<M$。在 $Q$ 內靠近 $\xi=\gamma=0$ 的角取 $q$，令 $w=BDq$。兩次旋轉合成平移，直接算出

$$
\begin{aligned}
h_0 &= 2\varphi-\xi,\\
h_1 &= 2+\varphi+\varphi\gamma,\\
h_2 &= 1+2\varphi-L+\xi+\gamma,\\
h_3 &= 1+2\varphi-\varphi L+\tau\xi-\gamma,\\
h_4 &= 2+\varphi-L-\tau\xi-\varphi\gamma .
\end{aligned}\tag{2}
$$

當 $\xi=\gamma=0$ 時，除了 $h_0$ 碰到上界，式 (1) 全是嚴格不等式。令 $\xi,\gamma$ 為充分小的正數就全都成立。例如可以選

$$
0<\xi,\quad 0<\gamma,\quad
\xi+\gamma<\min\{L,(M-L)/4\}.
$$

由第四節，$w$ 不能選 $Bw,Dw,Cw$，故它只能選 $Rw=Dq$。但第二節第三步已經強迫 $D^2q$ 選 $Dq$。這就是直接從第四輪三角形得到的矛盾。

$$
\boxed{D^2q\longrightarrow Dq\longleftarrow BDq}
$$

關鍵在於第三步占走的搭檔同時發生兩件事。一邊使 $q$ 在第四輪變成單選，另一邊使 $BDq$ 在五次閉合後完全無路可走。即便不執行第四步，矛盾也已存在。

## 六　鏡射軸附近的統一證明，包含右端點

當 $L=M$，式 (2) 的 $h_4$ 上限正好是 $2\varphi$，第五節的選點失效。以下改在 $BDQ$ 與其鏡像之間取點，對所有 $0<L\le M$ 都有效。

令 $q_0,q_1$ 是 $\overline Q$ 的兩個角，$(\xi,\gamma)$ 分別為 $(0,0)$ 與 $(L,0)$。定義

$$
A=BDq_0,\quad A'=SA,\qquad U=BDq_1,\qquad
E=\tfrac14(A+A'+U+SU).
$$

令 $W$ 為三角形 $AA'E$ 的內部。圖中紅色小三角形就是 $W$。式 (2) 特別給出

$$
H_0(A)=H_0(A')=2\varphi,\qquad
\boxed{H_1(A)-H_1(A')=L}.
$$

因此兩個角的間距與第四輪三角形由同一個 $L$ 控制。$H_0(E)=2\varphi-L/2$，故這三點圍出正面積。在 $(H_0,H_1)$ 平面中，$W$ 的底為 $L$、高為 $L/2$，$Q$ 的對應底為 $\varphi L$、高為 $L$。同一仿射變換會抵消面積比例，所以

$$
\boxed{|W|=\frac{|Q|}{2\varphi}}.
$$

令 $b=2+\varphi$，$k=1+2\varphi$。三個頂點的座標為

| 點 | $H_0$ | $H_1$ | $H_2$ | $H_3$ | $H_4$ |
|---|---|---|---|---|---|
| $A$ | $2\varphi$ | $b$ | $k-L$ | $k-\varphi L$ | $b-L$ |
| $A'$ | $2\varphi$ | $b-L$ | $k-\varphi L$ | $k-L$ | $b$ |
| $E$ | $2\varphi-L/2$ | $b-\varphi^2 L/4$ | $k-(2+\varphi)L/4$ | $k-(2+\varphi)L/4$ | $b-\varphi^2 L/4$ |

由 $M=2-\varphi$，$b-M=2\varphi$，$k-\varphi M=b$，$2\varphi-M/2>3$，三角形的所有內點均滿足

$$
3<h_0<2\varphi,\qquad
2\varphi<h_1,h_4<2+\varphi,\qquad
2+\varphi<h_2,h_3<1+2\varphi .
$$

這比式 (1) 更強。兩條短鏈同時排除 $Rw,Cw$，兩條五步閉合的路再排除 $Bw,Dw$。所以整塊 $W$ 的一般點都沒有搭檔。證畢。

## 七　哪些結論可以從這裡讀出

**為什麼門檻一致？** 對固定姿態，在最後這段區間內，第四輪出現與紅色區域出現有精確的面積比例。第四輪四塊面積合計 $4|Q|$，這裡選到的無法配對區域為其 $1/(8\varphi)$。這是這個構造能保證的面積，沒有宣稱算盡所有無法配對的位置。把 $W$ 選成這個大小是為了讓整段區間共用一個簡單證明。

**上確界還需要另一個方向。** 結合前稿對 $d>d_u$ 的直接檢查及同步傳播排除，就有可行距離皆不超過 $d_*$。再用前稿的可行序列 $d_m=d_* /(1+\varphi^{-3m})\uparrow d_*$，才得到上確界等於 $d_*$。這兩項沿用前稿，本篇獨立處理中間區間。當 $d=d_*$ 時 $L=0$，本篇的兩個開區域都消失，不能用這裡的矛盾排除該點。原作另有算術必要條件 $a\in2\mathbb Z[\varphi]$，而此時 $a=\varphi$，不滿足該條件。

**若要看有限點版本。** 取第六節的一般點 $w$，令 $y_i=G^iy$。五組 $By_i,B^3y_i,Dy_i,D^3y_i$ 共 20 個需求，所有搭檔都在五組 $y_i,Ry_i,B^2y_i,D^2y_i$ 中，因為 $Cy_i=Ry_{i-1}$。再加兩條短鏈的四個需求和 $w$，正好 25 個需求只有 24 個搭檔。這個計數是上面幾何證明的展開，仍然利用配對容量限制。沒有宣稱它與其他證書在結構上完全無關，也沒有宣稱點數最少。

### 核對方式與出處

- 附件 pentagon_ring.py 使用 Python 3.10 以上標準函式庫，以整數對表示 $\mathbb Z[\varphi]$。程式裡的字串按操作先後寫，故 DB 對應本文的 $BD$。
- 每個半平面條件都是參數的仿射函數。$Q$ 與 $W$ 在 $L=0$ 各縮成一點，在 $L=M$ 各有三個頂點，檢查這四個參數頂點即可。第五節靠角的子三角形則沿 $L=M/5$ 分成兩段。程式另核對 25 對 24 的相異性及鄰接關係，且任意刪除一個需求後，剩餘需求都能配到不同搭檔。這是精確算術核對，未做證明助理形式化。
- 先前筆記 Pentagon-shared-circuits.md 第七節給出同步輪數與 $Q$，Pentagon-no-template.md 給出可行序列。附件只核對本篇用到的局部幾何和有限點證書。
- 固定姿態與端點的獨立算術限制見 [Cinna Davis 與 OpenAI Codex，Centers.md](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md#the-other-flags-on-the-same-lines-force-both-coefficients-to-be-even)。
