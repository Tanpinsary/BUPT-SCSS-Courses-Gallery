# 数学分析（上）复习提纲

## 一、极限

1. 函数极限
   $$\lim_{x \to \infty}f(x) = A$$
   注意$f(x)$在$U(X_0)$局部有界

   数列极限
   $$\lim_{n \to \infty}a_n = a$$
   注意$a_n$有界

2. 收敛准则

   - 夹逼准则
   - 单调有界准则
   - 柯西收敛准则

3. 无穷小之间的比较（洛必达法则）

   - 等价无穷小
   - 同阶无穷小
   - 高阶无穷小

4. 两个重要极限
   $$\begin{align}
   \lim_{x \to 0}\frac{x}{\sin x} &= 1 \\
   \lim_{x \to 0}(1 + x)^{\frac{1}{x}} &= e
   \end{align}$$

## 二、连续

1. 连续判定条件
   $$\begin{align}
   \lim_{x \to x_0}f(x) &= A\\
   f(x_0)&\text{存在}\\
   f(x_0) &= A\\
   \end{align}$$
   连续意味着极限存在，在有限闭区间上

   - 有界
   - 最值定理
   - 介值定理（零点定理）

2. 不连续 => 间断点

   - 第一类间断点 

     左右极限都存在

     - $f(x_0^+) = f(x_0^-)$ 可去
     - $f(x_0^+)\neq f(x_0^-)$ 跳跃

   - 第二类间断点

     左右极限至少有一个不存在

     - 无穷间断点
     - 振荡间断点

## 三、导数

1. 定义
   $$\lim_{x \to x_0}  \frac{f(x)-f(x_0)}{x - x_0} = f'(x)$$

   - 即：差商的极限存在

     即：$f(x) \to f(x_0)$

     即：连续

     即：极限存在

   - 四则运算
     $$\begin{align}
     (uv)' &= uv' + u'v\\
     \left(\frac{u}{v}\right)' &= \frac{u'v - uv'}{v^2}
     \end{align}$$

   - 复合函数求导链式法则
     $$[f(g(x))]' = f'(g(x)) \cdot g'(x)$$

   - 反函数求导法则
     $$\frac{dy}{dx} = \frac{1}{\frac{dx}{dy}}$$

2. 参数方程求导
   $$\begin{align}
   \text{由}\begin{cases}
   x = x(t)\\
   y = y(t)\\
   \end{cases}
   \\
   \text{得}\frac{dy}{dx} = \frac{y'(t)}{x'(t)}
   \end{align}$$

3. 高阶求导：莱布尼茨公式
   $$(uv)^{(n)} = \sum_{k=0}^{n} C_n^k u^{(n-k)} v^{(k)}$$

4. 隐函数求导
   $$\begin{align}
   F(x,y) = 0\\
   \text{将y看成x的函数，方程两边求导，按照复合函数链式求导法则}\\
   \frac{d}{dx}F(x, y(x)) = 0
   \end{align}$$

## 四、微分

1. 定义
   $$\begin{align}
   y &= f(x)\\
   \Delta y &= A \Delta x + o(\Delta x)
   \end{align}$$
   => 可微（与可导等价）

   => $A = f'(x_0)$

   => $\Delta y \approx dy \quad (|\Delta x| \text{很小})$
   
2. 高阶微分
   $$\begin{align*}
   dy &= f'(x) dx \\
   \Rightarrow d^2y &= d(dy) = d(f'(x) dx) = f''(x) (dx)^2 \\
   \Rightarrow d^n y &= f^{(n)}(x) (dx)^n \quad \text{高阶微分}
   \end{align*}$$

## 五、中值定理

- 前提条件：

  - 闭区间连续

  - 开区间可导

- 三大中值定理：

   $$\text{罗尔定理} \quad (f(b) = f(a)) \Rightarrow \exists \xi \in (a, b) \text{ 使得 } f'(\xi) = 0$$

   $$\text{拉格朗日中值定理} \quad \exists \xi \in (a, b) \text{ 使得 } f'(\xi) = \frac{f(b) - f(a)}{b - a}$$

   $$\text{柯西中值定理} \quad \exists \xi \in (a, b) \text{ 使得 } \frac{f'(\xi)}{g'(\xi)} = \frac{f(b) - f(a)}{g(b) - g(a)} \quad (g'(x) \neq 0)$$

## 六、极值点与拐点

1. **驻点**
   函数$f(x)$的驻点发生在其一阶导数$f'(x)$为零或不存在的地方
   $$f'(x_0) = 0 \quad \text{或} \quad f'(x_0) \text{ 不存在}$$

2. **极值点**：

   - **极大值**：如果函数$f(x)$在$x_0$处的一阶导数从正变负，那么$x_0$是极大值点
     $$f'(x) > 0 \text{ 当 } x < x_0 \quad \text{且} \quad f'(x) < 0 \text{ 当 } x > x_0$$

   - **极小值**：如果函数$f(x)$在$x_0$处的一阶导数从负变正，那么$x_0$是极小值点
     $$f'(x) < 0 \text{ 当 } x < x_0 \quad \text{且} \quad f'(x) > 0 \text{ 当 } x > x_0$$

3. **凹凸性**
   $$\begin{align}
   y''(x_0) > 0 \quad \text{凹} \\
   y''(x_0) < 0 \quad \text{凸}
   \end{align}$$
   
4. **拐点**：
   拐点发生在函数的二阶导数$f''(x)$改变符号的地方，意味着函数的凹凸性在该点发生变化
   $$f''(x_0) = 0 \quad \text{或} \quad f''(x_0) \text{ 不存在} \quad \text{且} \quad \text{符号变化}$$
   
5. 

## 七、泰勒定理

- $f(x)$在$x_0$处$n$阶可导

则：
$$f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!} (x - x_0)^k + o((x - x_0)^n)$$
其中：$o((x - x_0)^n)$称为皮亚诺余项

- 若在包含$x_0$的区间上$n+1$阶可导

则：
$$f(x) = \sum_{k=0}^{n} \frac{f^{(k)}(x_0)}{k!} (x - x_0)^k + \frac{f^{(n + 1)}(\theta x_0)}{(n + 1)!}(x - x_0)^{n + 1} \quad \theta \in (0, 1)$$
其中：$\frac{f^{(n + 1)}(\theta x_0)}{(n + 1)!}(x - x_0)^{n + 1}$称为拉格朗日余项

- 当$x_0 = 0$时，称为麦克劳林公式（求解极限或证明不等式的好帮手）

  - 常见的麦克劳林公式
    $$\begin{align}
    e^x &= 1 + x + \frac{x^2}{2!} + \cdots + \frac{x^n}{n!} + o_n(x^{n+1})\\
    \sin x &= x - \frac{x^3}{3!} + \cdots + (-1)^{m+1} \frac{x^{2m-1}}{(2m-1)!} + o_{2m+1}(x^{2m+1})\\
    \cos x &= 1 - \frac{x^2}{2!} + \frac{x^4}{4!} + \cdots + (-1)^m \frac{x^{2m}}{(2m)!} + o_{2m+2}(x^{2m+2})\\
    \ln(1+x) &= x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \cdots + (-1)^{n-1} \frac{x^{n}}{n} + o_{n+1}(x^{n+1})\\
    (1+x)^d &= 1 + dx + \cdots + \frac{d(d-1)\cdots(d-n+1)}{n!} x^n + o_{n+1}(x^{n+1})
    \end{align}$$
  
- 

## 八、积分

1. 定义 特殊形式的极限
   $$\int_{a}^{b} f(x) \, dx = \sum_{\lambda \to 0} f(\xi_i) \Delta x_i$$

   - 存在条件
     - 连续
     - 有有限个第一类间断点

2. 牛顿-莱布尼茨公式
   $$\int_{a}^{b} f(x) \, dx = F(x) \big|_{a}^{b} = F(b) - F(a)$$

3. 不定积分 => 所求得函数族
   $$\int f(x) \, dx = F(x) + C$$

4. 初等函数不定积分法

   - 换元法
   - 分部积分法

5. 积分上限函数的求导
   $$\begin{align}
   \frac{d}{dx} \left( \int_{a}^{x} f(t) \, dt \right) &= f(x)\\
   \frac{d}{dx} \left( \int_{h(x)}^{g(x)} f(t) \, dt \right) &= f(g(x)) \cdot g'(x) - f(h(x)) \cdot h'(x)
   \end{align}$$
   
6. 有理函数的不定积分：

   假分式 => 真分数 => 分解为$\frac{1}{(x - a)^k}$和$\frac{Ax + B}{(x^2 + px + q)^2}$

7. 定积分的应用

   旋转体的体积

   - 绕x轴旋转体积
     $$\int_{a}^{b} \pi f^2(x) \, dx$$

   - 绕y轴旋转体积
     $$\int_{c}^{d} \pi \phi^2(y) \, dy$$

## 九、反常积分

- 分类

  - 无穷限
    $$\int_{a}^{+\infty} f(x) \, dx$$

  - 无界积分
    $$\int_{a}^{b} \frac{1}{(x - a)^q} \, dx$$

- 计算方法
  $$\int_{a}^{+\infty} f(x) \, dx = F(x) \big|_{a}^{+\infty} = F(+\infty) - F(a)$$

- 敛散性：找标杆
  $$\int_{a}^{+\infty} \frac{1}{x^p} \, dx =
  \begin{cases}
  p > 1 \quad \text{收敛} \\
  p \leq 1 \quad \text{发散}
  \end{cases}$$
  $$\int_{a}^{b} \frac{1}{(x - a)^q} \, dx =
  \begin{cases}
  q < 1 \quad \text{收敛} \\
  q \geq 1 \quad \text{发散}
  \end{cases}$$

## 十、微分方程

1. 类型

   - 可分离变量
   - 常数变易法
   - 高阶线性常系数齐次方程通解

2. 可分离变量

   - 常规
     $$\frac{dy}{dx} = f(x)g(y)$$
     $$\Rightarrow \int \frac{dy}{g(y)} = \int f(x) \, dx$$

   - 齐次方程
     $$\begin{align}
     &\qquad\qquad\frac{dy}{dx} = f\left(\frac{y}{x}\right)\\
     &\Rightarrow \text{令} u = \frac{y}{x}, \text{则} \quad x \frac{du}{dx} + u = f(u)\\
     &\Rightarrow \int \frac{du}{f(u) - u} = \int \frac{1}{x} \, dx
     \end{align}$$
     
     若齐次有系数
     $$\frac{dy}{dx} = f\left(\frac{ax + by}{cx + dy}\right) = g\left(\frac{y}{x}\right)$$
     
     若齐次同时含有常数项
     $$\begin{align*}
     &\text{如果 } ad \neq bc \Rightarrow \left\{
     \begin{array}{l}
     ax + by + m = 0 \\
     cx + dy + s = 0
     \end{array}
     \right. \Rightarrow \left\{
     \begin{array}{l}
     X = x - x_0 \\
     Y = y - y_0
     \end{array}
     \right. \\
     &\frac{dy}{dx} = f\left(\frac{aX + bY}{cX + dY}\right) = g\left(\frac{Y}{X}\right)\\
     &\text{如果 } ad = bc \Rightarrow cx + dy = t(ax + by) \\
     &v = ax + by, \quad \frac{dy}{dx} = f\left(\frac{v + m}{tv + s}\right) \Rightarrow \frac{dv}{dx} - a = b f\left(\frac{v + m}{tv + s}\right)
     \end{align*}$$

3. 常数变易法

   对于：
   $$\frac{dy}{dx} + p(x)y = q(x)$$

   若
   $$\begin{cases}
   q(x) \equiv 0 \quad \text{则转换为可分离变量类型} \Rightarrow y = f(x, c)\\
   q(x) \neq 0 \quad c \rightarrow u(x) \Rightarrow y = f(x, u(x)) \rightarrow u(x) \text{带入}
   \end{cases}$$

   一般的，我们有公式：
   $$y = e^{-\int p(x) \, dx} \left( \int q(x) e^{\int p(x) \, dx} \, dx + C \right)$$

   特殊地，对于伯努利方程
   $$\frac{dy}{dx} + p(x)y = q(x)y^n$$

   我们可以：
   $$\text{设} z = y^{1 - n}$$

   那么有
   $$\frac{dz}{dx} + (1 - n)p(x)z = (1 - n)q(x)$$

   再次带入常数变易法，所得即为$z$，接着求解$y$

4. 高阶可降次微分方程
   $$\begin{cases}
   y^{(n)} = f(x) \Rightarrow n \text{次不定积分} \\
   y'' = f(x, y') \Rightarrow 令 y' = p(x) \Rightarrow y'' = p'(x) \\
   y'' = f(y, y') \Rightarrow 令 y' = q(x) \Rightarrow y' \neq q'(x)
   \end{cases}$$

5. 高阶线性常系数微分方程

   - 解的结构

     齐次方程通解 + 非齐次方程的特解

     前者由特征方程确定，后者可由非齐次项$f(x)$得出

   - 特征方程确定通解
     $$\begin{align}
     &y^{(n)} + a_1 y^{(n-1)} + \cdots + a_{n-1} y' + a_n y = 0\\
     \text{对应的特征方程是}\\
     &r^n + a_1 r^{n-1} + \cdots + a_{n-1} r + a_n = 0\\
     \text{解得：}\\
     &r_1, r_2, \ldots, r_n\\
     \text{对应}\\
     &e^{r_1 x}, e^{r_2 x}, \ldots, e^{r_n x}\\
     \text{则齐次通解为：}\\
     &C_1 e^{r_1 x} + C_2 e^{r_2 x} + \cdots + C_n e^{r_n x}
     \end{align}$$

     注意：
     $$\begin{align*}
     &\text{若 } r_1 = r_2 = \cdots = r_k \text{（即：$k$ 重根）} \\
     &\text{则存在 $k$ 个线性无关的解：} \\
     &e^{r_1 x}, x e^{r_1 x}, \ldots, x^{k-1} e^{r_1 x} \\
     &\text{若 } r = \alpha \pm i\beta \text{（成对复根）} \\
     &\text{则由欧拉公式 } e^{ix} = \cos x + i \sin x \text{ 得到一组线性无关的解：} \\
     &e^{\alpha x} \cos \beta x, e^{\alpha x} \sin \beta x \\
     &\text{进一步假设若为 $k$ 重根，则：} \\
     &e^{\alpha x} \cos \beta x, x e^{\alpha x} \cos \beta x, \ldots, x^{k-1} e^{\alpha x} \cos \beta x \\
     &e^{\alpha x} \sin \beta x, x e^{\alpha x} \sin \beta x, \ldots, x^{k-1} e^{\alpha x} \sin \beta x \\
     &\text{为其 $2k$ 个线性无关解。}
     \end{align*}$$

   - 非齐次方程特解$y^{*}$ 其形式几乎由非齐次项$f(x)$确定

     - 若
       $$f(x) = e^{\lambda x} P_n(x)$$
       则
       $$y^{*} = e^{\lambda x} Q_n(x) \cdot x^k$$
       $$\text{其中}\lambda \text{应为 $k$ 重特征根}$$

     - 若
       $$f(x) = e^{\lambda x} (P_n(x) \cos \omega x + \widetilde{P}_m(x) \sin \omega x)$$
       则
       $$y^{*} = e^{\lambda x} x^k (Q_s(x) \cos (\omega x) + \widetilde{Q}_s \sin (\omega x))$$
       $$\text{其中}\lambda \pm i\omega \text{应为 $k$ 重特征根}$$
       $$s = \max(m, n)$$