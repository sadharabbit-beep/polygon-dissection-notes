# 正奇數邊形四等分的旋轉中心

**結論**　沿五邊形原作的方式，用一次旋轉和一道鏡射產生四份。若旋轉角取「轉到最接近正對面的頂點」的角度，則對每個奇數 $n\ge 3$，所有可行的中心都滿足

$$
\boxed{
 C=d\,e^{\pm i(n-1)\pi/(2n)},\qquad
 0<d<\sin\frac{\pi}{2n},\qquad
 \frac{1}{4d}\in\mathbb Z[2\cos(2\pi/n)].
}
$$

這裡外接圓半徑設為 $1$。因此，此模型下所有可行中心至多可數。下文證明的是必要條件。距離上界未必銳利，落在環內也不保證拼得出來。

## 1　固定問題

令 $n\ge 3$ 為奇數，並記

$$
\alpha=\frac{\pi}{n},\quad \zeta=e^{2i\alpha},\quad
h=\cos\alpha,\quad s=\sin\alpha,\quad
A_n=\mathbb Z[\zeta+\zeta^{-1}],\quad E_n=\mathbb Z[\zeta].
$$

令 $P$ 是頂點為 $\zeta^j$ 的正 $n$ 邊形，以實軸為鏡軸，定義

$$
S(z)=\bar z,\qquad R(z)=C+\rho(z-C),\qquad
\rho=\zeta^k,\quad 1\le k<n.
$$

假設存在有限個非退化閉多邊形的聯集 $Q$，使 $Q,RQ,SQ,SRQ$ 內部兩兩不交、聯集為 $P$。容許每份不連通，容許共用邊界，切線方向任意。寫 $y=|\operatorname{Im}C|$ 與 $d=|C|$。

**定理一（任意步數）**　對每個上述 $k$，皆有

$$
y>0,\qquad
\frac{1+h}{8ys}\in A_n,\qquad
\frac{s}{4y}\in A_n.
$$

若另知 $C=d e^{ij\pi/n}$，其中 $j$ 是整數，則 $1/(4d)\in A_n$。這包含固定 $C=d\zeta$、$\rho=\zeta^2$ 的推廣。

**定理二（最大步數）**　令 $k=(n-1)/2$，即旋轉角為 $\pi-\alpha$。無須指定中心方向，就有本頁開頭的三個必要條件。五邊形時這兩種推廣重合，七邊形時分別轉 $4\pi/7$ 與 $6\pi/7$。

## 2　純虛數部分的整數分解

設 $\eta=\zeta^{(n-1)/2}=e^{i(\pi-\alpha)}$。因為 $\gcd((n-1)/2,n)=1$，$\eta$ 仍是本原 $n$ 次單位根。利用恆等式

$$
x^{r+1}+x^{-(r+1)}
=(x+x^{-1})(x^r+x^{-r})-(x^{r-1}+x^{-(r-1)})
$$

可知 $E_n=\mathbb Z[\eta]$ 且 $A_n=\mathbb Z[\eta+\eta^{-1}]=\mathbb Z[2h]$。最後一步用到 $\eta+\eta^{-1}=-2h$。

關鍵是精確的整數等式

$$
\boxed{E_n\cap i\mathbb R=(\eta-\eta^{-1})A_n=2is A_n.}
$$

令 $b=-\sum_{r=1}^{(n-1)/2}\eta^r$。因為所有 $n$ 次單位根的和為零，故 $b+\bar b=1$。若 $w\in E_n$ 為純虛數，則

$$
w=bw-\overline{bw}.
$$

將 $bw$ 展成 $\eta$ 的整數多項式，便知 $w$ 是各 $\eta^r-\eta^{-r}$ 的整數線性組合。而

$$
u_r=\frac{\eta^r-\eta^{-r}}{\eta-\eta^{-1}},\quad
u_0=0,\quad u_1=1,\quad
u_{r+1}=(\eta+\eta^{-1})u_r-u_{r-1},
$$

所以 $u_r\in A_n$。反向包含顯然成立。這個證明避免了從 $w-\bar w=2w$ 再除以 $2$，也完全不要求 $n$ 是質數。

## 3　鏡軸繞行一圈能平移多遠

令 $G=\langle R,S\rangle$，實軸記作 $L_0$。凡 $g\in G$ 滿足 $gL_0=L_0$，它限制到實軸上的作用都是平移，平移量屬於

$$
\Gamma=4ys A_n.
$$

事實上，改用座標 $w=z-C$，有 $R:w\mapsto\rho w$，$S:w\mapsto\bar w+\bar C-C$。因此任意複合的線性部分是 $w\mapsto\zeta^r w$ 或 $w\mapsto\zeta^r\bar w$，常數項在 $2iyE_n$ 裡。

若這個動作把實軸送回自身，則 $\zeta^r$ 必須是 $1$ 或 $-1$。奇數階排除 $-1$。換回原座標時，常數項只會加上 $0$ 或 $C-\bar C$，仍屬於 $2iyE_n$。平移量還必須是實數，故由第 2 節可知其落在 $4ys A_n$。當 $y=0$ 時，平移量只能是零。

## 4　為何要再乘一個 2

令 $H$ 為 $P$ 的上半部，$U=Q\cup RQ$，$B=\overline{\operatorname{int}(H\setminus U)}$。由 $U$ 和 $SU$ 拼滿 $P$ 可得，在邊界以外

$$
\mathbf 1_H=\mathbf 1_Q+\mathbf 1_{RQ}+\mathbf 1_B-\mathbf 1_{SB}.
$$

**在直線上標記端點。** 對有界多邊形聯集 $X$ 和直線 $L$，沿 $L$ 走。若兩側緊鄰區域對 $X$ 的歸屬不同，就記 $1$，相同則記 $0$。在這個分段常數改變的每一點 $p$，記一個端點 $(p,L)$。略過有限個分段點本身的取值。直線兩端的記號都是零，所以每條線的端點數均為偶數。這個端點操作在模 $2$ 下可相加，且與剛體運動相容。

**把端點連成圖。** 只留形如 $gL_0$ 的直線，其中 $g\in G$。它們的方向是某個 $\zeta^r$，正奇數邊形的各邊方向則是某個 $i\zeta^j$，兩類不可能平行，因為奇數次單位根中沒有 $\pm i$。所以在這些線上，$H$ 只有兩個端點 $(-h,L_0)$ 與 $(1,L_0)$。

以端點為頂點，把 $Q$ 的每個端點連到其 $R$ 像，把 $B$ 的每個端點連到其 $S$ 像。保留重邊與自環。上面的指示函數等式取模 $2$，正好說明圖中僅有上述兩個奇度頂點。圖是有限的，因為只有有限多條多邊形邊線貢獻端點。

**計算全部邊的位移。** 對每條保留的直線 $L$，選一個 $f_L\in G$ 把它送回 $L_0$，令 $f_{L_0}$ 為恆等。賦予 $(p,L)$ 實座標 $f_L(p)$。沿動作 $g=R$ 或 $S$ 的邊，座標差就是

$$
f_{gL}\circ g\circ f_L^{-1}
$$

在實軸上的平移量，依第 3 節屬於 $\Gamma$。**同一來源直線、同一動作的每一條邊，座標差都一樣，邊數又是偶數。** 因此全部有向邊的座標差總和落在 $2\Gamma$。把任何一條邊反向，總和只改變該差的兩倍，仍在 $2\Gamma$。

現在將邊重新定向，排成一條從 $-h$ 到 $1$ 的跡和若干閉跡。這可由添一條連接兩個奇度頂點的邊、分解成歐拉迴路、再拿掉所添邊得到。沿跡相加時，中間的座標全部抵消，故

$$
\boxed{1+h\in 2\Gamma=8ys A_n.}
$$

這一步若只追蹤一條從左到右的路徑，通常只能推出 $1+h\in\Gamma$，會丟失一個因子 $2$。

## 5　從鏡軸距離得到偏心距

因 $1+h>0$，必有 $y>0$。上述結論給出

$$
\frac{1+h}{8ys}\in A_n.
$$

乘上 $2-2h\in A_n$，利用 $1-h^2=s^2$，即得 $s/(4y)\in A_n$。

若 $C=d e^{ij\alpha}$，則 $y/d=|\sin(j\alpha)|$。由前述相同遞迴，$\sin(j\alpha)/\sin\alpha$ 是 $2h$ 的整數多項式（負指標用正弦奇性處理）。因此

$$
\boxed{\frac{1}{4d}=\frac{s}{4y}\,\frac{|\sin(j\alpha)|}{s}\in A_n.}
$$

定理一證畢。一般方向時，以上推導直接控制到鏡軸的距離 $y$，不能無條件換成 $d$。

## 6　最大步數時，兩個頂點決定中心方向

現在令 $\rho=\eta=e^{i(\pi-\alpha)}$。寫

$$
v=(1-\rho^{-1})C,\qquad R(z)=\rho(z-v).
$$

由 $Q,RQ\subseteq P$ 及 $\rho P=P$ 得

$$
Q\subseteq P+v,\qquad RQ\subseteq P-\rho v.
$$

另兩份分別落在它們的鏡像中。上節已知 $v\ne0$。

若頂點 $p$ 落在 $P+u$，則 $p-u\in P$。由該頂點的兩條鄰邊，向量 $u$ 與正向半徑 $p$ 的夾角至多為內角的一半 $\pi/2-\alpha$。

記 $A,B$ 分別是 $v$ 與 $-\rho v=e^{-i\alpha}v$ 對正實軸的無向夾角，取值在 $[0,\pi]$。取鏡像不改變這兩個數。

- 要覆蓋頂點 $1$，必須有 $\min(A,B)\le\pi/2-\alpha$。
- 要覆蓋頂點 $\rho$，它距正實軸的角度是 $\pi-\alpha$，故 $\max(A,B)\ge\pi/2$。
- 兩向量只相差 $\alpha$，故 $|A-B|\le\alpha$。

三式迫使 $\{A,B\}=\{\pi/2-\alpha,\pi/2\}$。由第二個向量是第一個順時針轉 $\alpha$ 得到，故 $\arg v$ 只能是 $\pi/2$ 或 $-\pi/2+\alpha$。又

$$
1-\rho^{-1}=2\cos(\alpha/2)e^{i\alpha/2},
$$

所以

$$
\boxed{C=d e^{\pm i(\pi-\alpha)/2}.}
$$

因 $(n-1)/2$ 為整數，這兩條射線都符合定理一的假設。故 $1/(4d)\in A_n$。

## 7　用左邊中點限制距離

可取上方射線。若中心在下方，改取 $Q'=SRQ$、$R'=SR^{-1}S$，四份只會重新排列，旋轉角不變，中心變成 $\bar C$。

此時 $v=it$，其中 $t=2d\cos(\alpha/2)>0$。包含 $RQ$ 與 $SRQ$ 的兩個平移多邊形都向右移了 $t\sin\alpha>0$，無法覆蓋最左邊的中點 $-h$。剩下兩個平移多邊形是 $P\pm it$。由於 $P$ 的左邊是從 $-h-is$ 到 $-h+is$，必須 $t\le s$，即 $d\le\sin(\alpha/2)$。

設

$$
\lambda_n=2\sin(\alpha/2)=2\cos\left(\frac{n-1}{2}\alpha\right)\in A_n.
$$

若 $d=\sin(\alpha/2)$，則 $\lambda_n/(4d)=1/2\in A_n$。但 $A_n$ 的元素都是代數整數，而有理代數整數必為整數，矛盾。故

$$
\boxed{0<d<\sin\frac{\pi}{2n}.}
$$

定理二證畢。

## 8　五邊形與七邊形

$\lambda_n$ 其實是單位，因為

$$
\lambda_n^{-1}=\frac{\sin((n-1)\alpha/2)}{\sin\alpha}\in A_n.
$$

所以 $1/(4d)\in A_n$ 與 $\lambda_n/(4d)\in A_n$ 等價。這就解釋了五邊形公式裡的黃金比例因子。

| 項目 | 正五邊形 | 正七邊形 |
|---|---|---|
| 最大步數旋轉角 | $4\pi/5$ | $6\pi/7$ |
| 中心方向 | $\pm 2\pi/5$ | $\pm 3\pi/7$ |
| 環 | $\mathbb Z[\varphi]$ | $\mathbb Z[c]$，$c=2\cos(2\pi/7)$ |
| $\lambda_n$ | $\varphi-1$ | $2-c^2=1/(1+c)$ |
| 本文所得距離上界 | $\sin(\pi/10)\approx0.309017$ | $\sin(\pi/14)\approx0.222521$ |

其中 $\varphi=(1+\sqrt5)/2$。七邊形由 $1+\sum_{j=1}^3(\zeta^j+\zeta^{-j})=0$ 得 $c^3+c^2-2c-1=0$。此三次式沒有有理根，故七邊形的條件可精確寫成

$$
\frac{1}{4d}=a+bc+ec^2,\qquad a,b,e\in\mathbb Z.
$$

若 $d$ 為正有理數，環條件迫使 $d=1/(4N)$，其中 $N$ 為正整數。七邊形取 $d=1/4$ 即通過環條件，卻超出幾何上界。這也給出一個環條件單獨不充分的例子。

## 9　適用範圍與出處

此證明只要求有限多邊形拼法，不依賴某張拼圖或某張權重表。它沒有證出七邊形的最佳上界，也沒有證出通過兩種必要條件的中心全都可行。任意 $m$ 份、任意擺放的全等分割需要另行分析。

五邊形的頂點角度論證與按直線計算端點奇偶性，沿用 OpenAI Codex 與 Cinna Davis 的 [Where can the center of the 144° turn be?](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md)。本文將這兩個論證推到奇數 $n$，利用 $b+\bar b=1$ 處理合數階的純虛數分解。本文未作首創性判定。
