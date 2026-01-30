# 数学分析（上）复习提纲

## 一、 极限

### 1. 定义与性质
- **函数极限**：$\lim_{x \to \infty}f(x) = A$
  - 注意：$f(x)$ 在 $U(x_0)$ 内局部有界。
- **数列极限**：$\lim_{n \to \infty}a_n = a$
  - 注意：收敛数列必有界。

### 2. 收敛准则
- **夹逼准则**（Squeeze Theorem）
- **单调有界准则**：单调有界数列必有极限。
- **柯西收敛准则**：数列 $\{a_n\}$ 收敛 $\Leftrightarrow \forall \varepsilon > 0, \exists N, \forall n, m > N, |a_n - a_m| < \varepsilon$。

### 3. 无穷小量比较
- 使用洛必达法则（L'Hôpital's rule）或泰勒展开：
  - **等价**：$\alpha \sim \beta \Rightarrow \lim \frac{\alpha}{\beta} = 1$
  - **同阶**：$\alpha = O(\beta)$
  - **高阶**：$\alpha = o(\beta)$

### 4. 两个重要极限
$$ \lim_{x \to 0}\frac{\sin x}{x} = 1 \qquad \lim_{x \to \infty}\left(1 + \frac{1}{x}\right)^x = e $$

---

## 二、 连续性

### 1. 连续判定条件
函数 $f(x)$ 在 $x_0$ 处连续 $\Leftrightarrow \lim_{x \to x_0} f(x) = f(x_0)$。具体包含：
1. $\lim_{x \to x_0}f(x) = A$ 存在；
2. $f(x_0)$ 有定义；
3. $A = f(x_0)$。

**闭区间连续函数的性质：**
- **有界性定理**
- **最大最小值定理**
- **介值定理（零点定理）**

### 2. 间断点分类
- **第一类间断点**（左右极限均存在）：
  - $f(x_0^+) = f(x_0^-)$：**可去间断点**
  - $f(x_0^+) \neq f(x_0^-)$：**跳跃间断点**
- **第二类间断点**（左右极限至少一个不存在）：
  - **无穷间断点**（极限为 $\infty$）
  - **振荡间断点**（如 $\sin \frac{1}{x}$）

---

## 三、 导数

### 1. 定义与基本规则
**导数定义**：
$$ f'(x_0) = \lim_{\Delta x \to 0} \frac{f(x_0 + \Delta x) - f(x_0)}{\Delta x} $$
- **连续与可导**：可导 $\Rightarrow$ 连续 $\Rightarrow$ 极限存在（反之不一定成立）。

**求导法则**：
- **四则运算**：
  $$ (uv)' = u'v + uv' \qquad \left(\frac{u}{v}\right)' = \frac{u'v - uv'}{v^2} $$
- **复合函数（链式法则）**：$[f(g(x))]' = f'(g(x)) \cdot g'(x)$
- **反函数求导**：$\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{1}{\frac{\mathrm{d}x}{\mathrm{d}y}}$

### 2. 特殊求导
- **参数方程**：若 $\begin{cases} x = x(t) \\ y = y(t) \end{cases}$，则 $\frac{\mathrm{d}y}{\mathrm{d}x} = \frac{y'(t)}{x'(t)}$。
- **隐函数求导**：对 $F(x, y) = 0$ 两边关于 $x$ 求导，将 $y$ 视为 $y(x)$。
- **高阶导数（莱布尼茨公式）**：
  $$ (uv)^{(n)} = \sum_{k=0}^{n} C_n^k u^{(n-k)} v^{(k)} $$

---

## 四、 微分

### 1. 定义与关系
若 $\Delta y = A \Delta x + o(\Delta x)$，则称 $f$ 在 $x_0$ 可微。
- **等价性**：在元函数中，可微 $\Leftrightarrow$ 可导，且 $A = f'(x_0)$。
- **线性近似**：$\mathrm{d}y = f'(x) \mathrm{d}x \approx \Delta y$。

### 2. 高阶微分
$$ \mathrm{d}^n y = f^{(n)}(x) (\mathrm{d}x)^n $$

---

## 五、 中值定理
**前提条件**：在 $[a, b]$ 上连续，在 $(a, b)$ 内可导。

- **罗尔定理 (Rolle)**：若 $f(a) = f(b) \Rightarrow \exists \xi \in (a, b), f'(\xi) = 0$。
- **拉格朗日中值定理**：$\exists \xi \in (a, b), f'(\xi) = \frac{f(b) - f(a)}{b - a}$。
- **柯西中值定理**：$\exists \xi \in (a, b), \frac{f'(\xi)}{g'(\xi)} = \frac{f(b) - f(a)}{g(b) - g(a)}$。

---

## 六、 极值、凹凸性与拐点

1.  **驻点**：满足 $f'(x) = 0$ 的点。
2.  **极值点判定**：
    - **第一充分条件**：$f'(x)$ 在 $x_0$ 两侧异号。
    - **第二充分条件**：$f'(x_0)=0$ 且 $f''(x_0) \neq 0$（$f'' < 0$ 极大值，$f'' > 0$ 极小值）。
3.  **凹凸性**：$f''(x) > 0$（凹/谷），$f''(x) < 0$（凸/峰）。
4.  **拐点**：$f''(x_0) = 0$（或不存在）且两侧二阶导数符号改变的点。

---

## 七、 泰勒定理

### 1. 泰勒公式
- **带皮亚诺(Peano)余项**（局部）：
  $$ f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!} (x - x_0)^k + o((x - x_0)^n) $$
- **带拉格朗日(Lagrange)余项**（整体）：
  $$ f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!} (x - x_0)^k + \frac{f^{(n + 1)}(\xi)}{(n + 1)!}(x - x_0)^{n + 1}, \quad \xi \in (x_0, x) $$

### 2. 常用麦克劳林展开 ($x_0 = 0$)
- $e^x = 1 + x + \frac{x^2}{2!} + \cdots + \frac{x^n}{n!} + o(x^n)$
- $\sin x = x - \frac{x^3}{3!} + \cdots + (-1)^{m-1} \frac{x^{2m-1}}{(2m-1)!} + o(x^{2m})$
- $\cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} + \cdots + (-1)^m \frac{x^{2m}}{(2m)!} + o(x^{2m+1})$
- $\ln(1+x) = x - \frac{x^2}{2} + \cdots + (-1)^{n-1} \frac{x^{n}}{n} + o(x^n)$
- $(1+x)^\alpha = 1 + \alpha x + \frac{\alpha(\alpha-1)}{2!}x^2 + \cdots$

---

## 八、 积分学

### 1. 定积分定义
$$ \int_{a}^{b} f(x) \, \mathrm{d}x = \lim_{\lambda \to 0} \sum_{i=1}^{n} f(\xi_i) \Delta x_i $$
- **可积条件**：连续，或有有限个第一类间断点。

### 2. 基本定理与计算
- **牛顿-莱布尼茨公式**：$\int_{a}^{b} f(x) \, \mathrm{d}x = F(b) - F(a)$。
- **积分上限函数求导**：
  $$ \frac{\mathrm{d}}{\mathrm{d}x} \int_{h(x)}^{g(x)} f(t) \, \mathrm{d}t = f(g(x)) \cdot g'(x) - f(h(x)) \cdot h'(x) $$
- **计算方法**：换元积分法、分部积分法 $\int u \mathrm{d}v = uv - \int v \mathrm{d}u$。

### 3. 应用
- **旋转体体积**：
  - 绕 $x$ 轴：$V = \int_{a}^{b} \pi f^2(x) \, \mathrm{d}x$
  - 绕 $y$ 轴：$V = \int_{a}^{b} 2\pi x f(x) \, \mathrm{d}x$ （柱壳法）

---

## 九、 反常积分
1.  **无穷限反常积分**：$\int_{a}^{+\infty} f(x) \mathrm{d}x$。
2.  **瑕积分（无界函数）**：$\int_{a}^{b} f(x) \mathrm{d}x$，其中 $b$ 为瑕点。
3.  **收敛性判别（$p$-级数标杆）**：
    - $\int_{a}^{+\infty} \frac{1}{x^p} \mathrm{d}x$：$p > 1$ 收敛，$p \leq 1$ 发散。
    - $\int_{a}^{b} \frac{1}{(x-a)^q} \mathrm{d}x$：$q < 1$ 收敛，$q \geq 1$ 发散。

---

## 十、 微分方程

### 1. 一阶方程
- **可分离变量**：$\frac{\mathrm{d}y}{\mathrm{d}x} = f(x)g(y) \Rightarrow \int \frac{\mathrm{d}y}{g(y)} = \int f(x) \mathrm{d}x$。
- **齐次方程**：$\frac{\mathrm{d}y}{\mathrm{d}x} = f(\frac{y}{x})$，令 $u = \frac{y}{x}$，则 $y' = u + xu'$。
- **线性方程**：$y' + p(x)y = q(x)$。
  - **通解公式**：$y = e^{-\int p(x) \mathrm{d}x} \left( \int q(x) e^{\int p(x) \mathrm{d}x} \mathrm{d}x + C \right)$。
- **伯努利方程**：$y' + p(x)y = q(x)y^n$，令 $z = y^{1-n}$ 线性化。

### 2. 高阶可降阶方程
- $y^{(n)} = f(x)$：连续积分 $n$ 次。
- $y'' = f(x, y')$：缺 $y$，令 $p = y'$，则 $y'' = \frac{\mathrm{d}p}{\mathrm{d}x}$。
- $y'' = f(y, y')$：缺 $x$，令 $p = y'$，则 $y'' = p \frac{\mathrm{d}p}{\mathrm{d}y}$。

### 3. 高阶线性常系数微分方程
**解的结构**：通解 $y = Y \text{(齐次通解)} + y^* \text{(非齐次特解)}$。

#### (1) 齐次方程通解确立
对应特征方程：$r^n + a_1 r^{n-1} + \cdots + a_n = 0$。

| 特征根情况 | 对应通解中的项 |
| :--- | :--- |
| **单实根** $r$ | $C e^{rx}$ |
| **$k$ 重实根** $r$ | $(C_0 + C_1 x + \cdots + C_{k-1} x^{k-1}) e^{rx}$ |
| **单复根** $r = \alpha \pm i\beta$ | $e^{\alpha x} (C_1 \cos \beta x + C_2 \sin \beta x)$ |
| **$k$ 重复根** $\alpha \pm i\beta$ | $e^{\alpha x} [P_{k-1}(x) \cos \beta x + Q_{k-1}(x) \sin \beta x]$ |

#### (2) 非齐次方程特解 $y^*$ (待定系数法)
根据 $f(x)$ 形式设定 $y^*$：

- **类型 I**：$f(x) = e^{\lambda x} P_n(x)$
  - 设定 $y^* = x^k Q_n(x) e^{\lambda x}$
  - 其中 $k$ 是 $\lambda$ 作为特征方程根的重复次数（非根则 $k=0$）。

- **类型 II**：$f(x) = e^{\lambda x} [P_n(x) \cos \omega x + P_m(x) \sin \omega x]$
  - 设定 $y^* = x^k e^{\lambda x} [Q_s(x) \cos \omega x + R_s(x) \sin \omega x]$
  - 其中 $s = \max(n, m)$，$k$ 是 $\lambda \pm i\omega$ 作为特征方程根的重复次数。