# 為什麼會出現 1,042 與 11,554？

以下推論針對兩組鏡像、轉角 144°、有限個多邊形的設定。結論是切線數的必要下界。本篇的 $d_0$ 指原作距離，也就是總覽中的 $d_1$。$k=4$ 的例子見 [m2.json](../examples/m2.json)。以下下界本身不保證候選半徑可行。

## 定理

設 $d_0$ 為原作中心離正五邊形中心的距離，$d>d_0$ 為另一個精確解的距離，$\delta=d/d_0-1$。給定 $0<\varepsilon<1/(\varphi^3-1)$，搜尋範圍為 $0<\delta\le\varepsilon$。取最小的整數 $k$ 使

$$
\delta_k=\frac1{\varphi^k-1}\le\varepsilon,
\qquad \varphi=\frac{1+\sqrt5}{2}.
$$

則 $k\ge4$。令 $L_0=2,\ L_1=1,\ L_{j+2}=L_{j+1}+L_j$。由下述算術條件和五角星寬度界，可得內部極大直線段數 $M$ 的下界

$$
M\ \ge\ B_k=
\begin{cases}
2L_{k-2},& k\text{ 為奇數},\\
2L_{k-2}-2,& k\text{ 為偶數}.
\end{cases}
$$

| 相對外移的容許範圍 | $k$ | $\delta_k$ | $B_k$ |
|---|---:|---:|---:|
| $0<\delta\le 1\%$ | 10 | 0.81972676% | 92 |
| $0<\delta\le 0.5\%$ | 12 | 0.31152949% | 244 |
| $0<\delta\le 0.1\%$ | 15 | 0.07336753% | 1,042 |
| $0<\delta\le 0.01\%$ | 20 | 0.00661113% | 11,554 |

例子中的 168 是早先構造的實際切線數，170 是另一個版本的切線數。先前「超過 170」只是較鬆的估計。這裡的數列計算不會推出 168、170 或本次的 3,284。

## 已知前提

使用 [Cinna Davis](https://itsdavis.com/) 與 OpenAI Codex 公開的 [Centers](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Centers.md) 及 [Pentagram](https://github.com/1337isnot1337/pentagon-dissection/blob/main/Pentagram.md) 裡的兩個必要條件。令 $a=2d_0/d$，則 $a=A+B\varphi$，其中 $A,B$ 均為偶整數。把 $\varphi$ 換成 $1-\varphi$ 所得的共軛記為 $a'$。若 $N=\lfloor(M-2)/2\rfloor$，則

$$
-3-\frac72\varphi-2\varphi^2 N
\ \le a' \le\
2+\frac92\varphi+2\varphi^2 N.
$$

## 從區間找到最小共軛

寫 $x=1-a/2=\delta/(1+\delta)$。由算術條件，$x\in\mathbb Z[\varphi]$。由 $k$ 的選法，

$$
0<x\le\varepsilon/(1+\varepsilon)<\varphi^{1-k}.
$$

令 $y=\varphi^k x=m+n\varphi$，則 $0<y<\varphi$。這裡用到一個很短的整數論證。若 $|y'|<\varphi$，由 $n=(y-y')/\sqrt5$ 知 $n$ 只能是 0 或 1。若為 1，$m$ 必須是 $-1$，此時 $y'=-\varphi$ 矛盾。故 $n=0$ 且 $y=1$。

由此可知只有兩種情況。

- $x=\varphi^{-k}$，故 $x'=(-\varphi)^k$。
- $|x'|\ge\varphi^{k+1}$。

由於 $a'=2-2x'$，第二種情況需要更大的切線預算。即使採用較寬鬆的共軛方向，$2\varphi^{k+1}-(5+7\varphi/2)$ 也大於 $2\varphi^k-9\varphi/2$，因為 $k\ge4$。所以要給全區間一個保守下界，可以只代入第一種情況。

## 取整產生盧卡斯數

代入五角星寬度界得

$$
N\ge\begin{cases}
\left\lceil\varphi^{k-2}-9/(4\varphi)\right\rceil,& k\text{ 為奇數},\\
\left\lceil\varphi^{k-2}-(5+7\varphi/2)/(2\varphi^2)\right\rceil,& k\text{ 為偶數}.
\end{cases}
$$

兩個常數分別約為 1.391 與 2.036。因為 $L_j=\varphi^j+(-1/\varphi)^j$，$j=k-2$ 為奇數時第一式等於 $L_j-1$，為偶數時第二式等於 $L_j-2$。再用 $M\ge2+2N$ 即得定理。這也解釋了為何當容許外移的非零距離趨近零，切線數的下界會以階梯狀成長。

## 這次的解落在哪裡？

$k=4$ 時，$1-\varphi^{-4}=3\varphi-4$，故 $a=6\varphi-8$，恰為本次成功搜尋的參數。$k=3$ 時外移超過 30%，已超過此模型的必要上界。$k=4$ 的這個單項下界很弱，不能用來估算本例最少需要幾條切線。
