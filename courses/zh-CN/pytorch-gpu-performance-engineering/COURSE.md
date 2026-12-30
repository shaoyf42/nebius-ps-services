> 中文译本（非官方）｜[对应英文原文](https://github.com/nebius/nebius-ps-services/blob/5adb8b405d02ff76437a75143ab371f2dcf06c8f/courses/pytorch-gpu-performance-engineering/COURSE.md)｜Copyright 2025 Nebius B.V.，Apache-2.0。原命令和代码保留，技术细节以原文为准。

<a name="pytorch-for-gpu-performance-engineering"></a>

# 面向 GPU 性能工程的 PyTorch

阅读 PyTorch 代码，识别它要求 GPU 完成的工作：计算、移动数据、使用内存或等待。这些基础知识为学习 [GPU 基础](../gpu-fundamentals/COURSE.md) 和后续性能实验做准备。

**开始前：** 具备基本 Python 知识即可。阅读不需要机器学习背景、GPU 或环境配置。示例使用少量构造的输入；其输出说明计算过程，而非实测性能。标有 **CUDA 示例** 的代码块，仅在实际运行时需要 NVIDIA GPU 与兼容的 PyTorch 环境。

**阅读路线：** 第 1–7 课讲解张量；第 8–11 课讲解执行与模型；第 12–16 课将它们与性能联系起来。浏览定义、示意图和带注释示例，再阅读简短的性能联系。预计引导式学习约 3 小时；没有实验或练习。已有经验的读者如果能够解释逐元素运算、共享存储、梯度模式和 GPU 执行完成机制，可以从第 16 课开始。

**记号：** 粗体等宽字体标示 PyTorch API，例如 **`shape`** 和 **`stride()`**。步幅（stride）是布局属性；**`stride()`** 读取它。普通等宽字体标示示例值和变量，例如 `[2, 3]` 和 `x`。样本、特征等轴的含义由应用定义。

<a name="1-a-tensor-is-data-with-a-description"></a>

## 1. 张量是带描述的数据

<a name="objective"></a>

### 学习目标

读取张量的 **`shape`**、**`dtype`**、**`device`** 和元素数量。

<a name="how-it-works"></a>

### 工作原理

PyTorch 是用于张量计算的库。张量是一组沿维度（也称为轴）排列的值。矩阵有两个轴：行与列。

张量还有元数据：用于描述其数值的信息。**`shape`** 列出各轴大小，**`dtype`** 描述每个值的存储方式，**`device`** 告诉你值存储在哪里。下方卡片描述同一个两行三列的张量。

![一个张量、三个属性和元素数量](../../pytorch-gpu-performance-engineering/reference/diagrams/tensor-description.svg)

**`torch.tensor`** 根据提供的值创建张量；**`numel()`** 统计其元素数。

```python
import torch  # Load the PyTorch library.

x = torch.tensor([[1., 2., 3.], [4., 5., 6.]])  # Create a tensor with two rows and three columns.
print(x.shape)  # Show the number of rows and columns.
print(x.dtype)  # Show the number format used for each value.
print(x.device)  # Show where the tensor is stored.
print(x.numel())  # Print the total number of elements in the tensor.
```

FP32 指 32 位浮点数，以 **`torch.float32`** 表示。CPU（中央处理器）运行 Python；GPU（图形处理器）可以并行进行张量计算。

这些示例使用 PyTorch 的普通默认值：小数值成为 CPU 上的 FP32 张量。整数序列使用 64 位整数格式 **`torch.int64`**。**`torch.ones`** 和 **`torch.zeros`** 分别用 1 或 0 填充指定形状；**`torch.arange`** 创建整数序列，如第 2 课所示。

<a name="shape-and-random-values"></a>

#### 形状与随机值

**`torch.rand`** 和 **`torch.randn`** 都接受各轴大小。区别在于选择数值的方式：

- **`torch.rand`** 在 0 到 1（不含 1）的范围内均匀采样。
- **`torch.randn`** 从标准正态分布采样：以 0 为中心、标准差为 1（衡量离散程度）的钟形分布。数值可以为负或大于 1。

曲线展示采样值更可能出现的位置。两种调用仍创建相同行列数。

![相同形状，不同采样规则](../../pytorch-gpu-performance-engineering/reference/diagrams/random-values.svg)

```python
# Create two rows of three random values from 0 up to, but not including, 1.
uniform = torch.rand(2, 3)
# Create the same shape with random values from a standard normal distribution.
normal = torch.randn(2, 3)
```

少量随机样本的平均值不一定为零。后续示例在需要确切结果时使用固定值。

**性能联系：** 元素数乘以每个元素的字节数，得到张量的数据大小。GPU 内存容量是能容纳多少字节；内存带宽是每秒能搬运多少字节。张量即使能装入内存，读写也可能耗费大量时间。

<a name="mental-model"></a>

### 理解要点

在阅读张量的运算之前，先了解它的各轴大小、存储数值格式以及位置。

<a name="2-dimensions-are-indexed-axes-with-sizes"></a>

## 2. 维度是有大小、可索引的轴

<a name="objective-1"></a>

### 学习目标

使用网格、行和列索引选择值，并解释切片与重塑产生的形状。

<a name="how-it-works-1"></a>

### 工作原理

轴是用于组织数值的维度。轴大小统计该轴上的条目数。**`shape`** 按顺序列出这些大小。这里 `[2, 3, 4]` 描述两个网格，每个有三行四列：`2 * 3 * 4 = 24` 个值。

索引（index，复数为 indices）是沿某个轴选择条目的整数。从零开始计数，因此索引 `0` 选择第一项，索引 `1` 选择第二项。网格是一张数值表；网格索引用于选取其中一张表。

| 轴编号 | 其索引选择的内容 | 大小 | 可用索引 |
| --- | --- | --- | --- |
| 0 | 一个网格 | 2 | `0`, `1` |
| 1 | 该网格中的一行 | 3 | `0`, `1`, `2` |
| 2 | 该行中的一列 | 4 | `0`, `1`, `2`, `3` |

从左到右读取索引：网格、行、列。下方高亮单元格包含值 `23`。

![选择一个网格、一行和一列](../../pytorch-gpu-performance-engineering/reference/diagrams/shape-axes.svg)

**`ndim`** 返回轴的数量。

```python
import torch  # Load the PyTorch library.

# Arrange 0 through 23 into two grids of three rows and four columns.
x = torch.arange(24).reshape(2, 3, 4)
print(x.ndim)  # Count and print the axes: grid, row and column.
print(x[1, 2, 3])  # Select and print the second grid, third row, fourth column.
```

<a name="selecting-a-grid-a-row-or-one-value"></a>

#### 选择网格、一行或单个值

每个索引都缩小选择范围。下面的示例继续使用同一个 `x`：

| 表达式 | 选择结果 | 结果形状 |
| --- | --- | --- |
| `x[0]` | 第一张网格：三行，每行四个值 | `[3, 4]` |
| `x[0, 1]` | 第一张网格的第二行：`[4, 5, 6, 7]` | `[4]` |
| `x[0, 1, 2]` | 该行第三个值：`6` | `[]` |

矩阵有两个轴，向量有一个轴，标量张量包含一个值且没有轴。上面三者的形状分别是 `[3, 4]`、`[4]` 和 `[]`。单元素向量的 **`shape`** 为 `[1]`：一个轴包含一个值。

<a name="keeping-a-group-with-a-slice"></a>

#### 用切片保留一组条目

切片选择一段条目并保留对应轴。`0:1` 表示从索引 `0` 开始，到索引 `1` 之前结束，因此选取第一张网格。

```python
print(x[0].shape)  # Select the first grid; show its row and column sizes.
print(x[0:1].shape)  # Select a group of one grid; keep and show all three axes.
```

两个结果均包含第一张网格的 12 个值。箭头显示索引如何移除网格轴，而切片如何保留它。

![一个网格与包含一个网格的组](../../pytorch-gpu-performance-engineering/reference/diagrams/index-versus-slice.svg)

单独的冒号 `:` 选择该轴的所有条目：

```python
print(x[:, :, 0])  # Select and print the first column from every row in every grid.
```

<a name="giving-the-same-values-a-new-shape"></a>

#### 赋予同一组值新的形状

**`reshape`** 将同一组值排列为新的轴大小，同时保留其读取顺序：

```python
flat = x.reshape(6, 4)  # Rearrange the same values into six rows of four columns.
print(flat.shape)  # Show the new row and column sizes.
```

两种形状均包含 24 个值。应用决定轴的含义：对于传感器数据，`[2, 3, 4]` 可以表示两个传感器，每个传感器有三次读数，每次读数包含四项测量。

**性能联系：** 将同一组值组合成不同形状会保留元素数，但可能改变后续运算执行的工作。选择较小区域可以减少该工作量；存储和复制规则将在第 6 课讲解。

<a name="mental-model-1"></a>

### 理解要点

形状列出各轴大小。索引选择一个条目；切片保留一个范围；重塑给相同数值新的排列方式。

<a name="3-broadcasting-reuses-values-across-axes"></a>

## 3. 广播跨轴复用数值

<a name="objective-2"></a>

### 学习目标

解释如何将一行偏置加到矩阵的每一行。

<a name="how-it-works-2"></a>

### 工作原理

广播允许不同形状但兼容的张量参与逐元素运算，无须显式复制重复的值。逐元素运算作用于互相对应的条目。从右向左比较轴大小：每一对都必须相同，或其中一个大小为 1。缺少的前导维度按大小 1 处理。

将形状为 `[3]` 的偏置加到 `[2, 3]` 矩阵时，两行复用相同的三个值。偏置就是加到数值上的偏移量。图中展示每列接收其对应的偏置值。

![一行偏置供两行输入使用](../../pytorch-gpu-performance-engineering/reference/diagrams/broadcast.svg)

```python
import torch  # Load the PyTorch library.

x = torch.tensor([[1., 2., 3.], [4., 5., 6.]])  # Create two rows of three values.
bias = torch.tensor([10., 20., 30.])  # Create one offset for each column.
y = x + bias  # Add the same column offsets to each row.
print(y)  # Show the two rows after adding the offsets.
```

**性能联系：** 广播复用偏置，不存储多余的偏置行。这减少了重复存储，但加法仍需读取输入、完成六次加法并存储六个输出。因此，小偏置也可能参与规模大得多的计算。

<a name="mental-model-2"></a>

### 理解要点

从右向左匹配轴大小，然后沿缺少或大小为 1 的轴复用数值。

<a name="4-element-wise-work-and-matrix-multiplication-differ"></a>

## 4. 逐元素运算与矩阵乘法不同

<a name="objective-3"></a>

### 学习目标

区分逐元素乘法（`*`）与矩阵乘法（`@`）。

<a name="how-it-works-3"></a>

### 工作原理

逐元素运算作用于对应条目。对于乘法，`*` 将每个条目与其对应项相乘。矩阵乘法用 `@` 表示，它将一行与一列组合：对应元素相乘，再将乘积相加。

图中追踪两种计算各自的首个输出值。只有矩阵乘法需要将多个乘积相加。

![相同输入可能对应不同算术](../../pytorch-gpu-performance-engineering/reference/diagrams/multiply.svg)

```python
import torch  # Load the PyTorch library.

a = torch.tensor([[1., 2.], [3., 4.]])  # Create the first two-by-two matrix.
b = torch.tensor([[5., 6.], [7., 8.]])  # Create the second two-by-two matrix.
print(a * b)  # Multiply matching entries and print the result.
print(a @ b)  # Multiply rows by columns, sum the products, and print the result.
```

对于两个矩阵，左矩阵的列数必须等于右矩阵的行数。`[2, 3]` 矩阵乘以 `[3, 4]` 矩阵得到 `[2, 4]`：两行四列的输出。

**性能联系：** 矩阵乘法对每个输出组合多个输入值，并可复用它们。逐元素乘法每读取一个值所做的计算更少。这有助于解释两类常见瓶颈：

| 瓶颈 | 简单含义 | 大张量的典型示例 |
| --- | --- | --- |
| 内存受限 | 数值读写比算术更限制速度 | 逐元素乘法：搬运每个值所需的计算很少 |
| 计算受限 | 算术比数值搬运更限制速度 | 复用输入进行大量计算的大型矩阵乘法 |

内存流量指读取与写入的字节。减少流量有助于内存受限工作；加快算术有助于计算受限工作。这些是待验证假设，而非 API 所保证的标签。
小型运算反而可能受启动开销限制，即提交和启动 GPU 工作所需的时间。上方微型示例用于教授算术，而不是说明 GPU 会遇到哪种限制。

<a name="mental-model-3"></a>

### 理解要点

`*` 将条目配对。`@` 将行与列组合。

<a name="5-reductions-remove-information-and-axes"></a>

## 5. 规约减少信息和维度

<a name="objective-4"></a>

### 学习目标

计算每行的平均值，并解释 **`keepdim`** 改变了什么。

<a name="how-it-works-4"></a>

### 工作原理

规约将多个值合并为更少的值。例如求和、平均值和最大值。

- **`dim`**：指定要规约的维度。
- **`mean()`**：计算平均值，将多个值规约为较少的值。
- **`keepdim=True`**：保留大小为 1 的被规约维度，而非移除它。

在此矩阵中，维度 0 是行，维度 1 是列；`-1` 表示最后一个维度。箭头展示每一行如何变成该行平均值。

![每行保留一个平均值](../../pytorch-gpu-performance-engineering/reference/diagrams/reduction.svg)

```python
import torch  # Load the PyTorch library.

x = torch.tensor([[1., 2., 3.], [4., 5., 6.]])  # Create two rows of three values.
print(x.mean(dim=1))  # Average across columns (dim 1); remove that axis.
means = x.mean(dim=1, keepdim=True)  # Average across columns; keep that axis with size 1.
print(x - means)  # Subtract each row's mean from every value in that row and print.
```

不指定 **`dim`** 参数时，**`mean()`** 将所有值合并为形状为 `[]` 的标量张量。

**性能联系：** 即便输出仅包含一个值，规约仍可能需要处理大量 GPU 数据。大型平均值运算通常面临内存带宽限制：相对少的算术运算需要读取全部输入。合并部分结果也需要计算，因此不能仅根据输出大小预测成本。

<a name="mental-model-4"></a>

### 理解要点

规约合并数值。**`keepdim`** 保持被规约轴的位置，便于后续广播。

<a name="6-views-change-interpretation-copies-move-values"></a>

## 6. 视图改变解释方式，复制搬运数值

<a name="objective-5"></a>

### 学习目标

使用步幅解释共享存储，并区分开销低的视图和可能有助于后续 GPU 工作的布局复制。

<a name="how-it-works-5"></a>

### 工作原理

视图是与另一张量共享存储值的张量。步幅（stride）是沿某个轴移动一个位置时需要跨越的存储元素数量。**`stride()`** 返回步幅；不移动或复制数值。对于按行存储的 `[2, 3]` 矩阵，步幅 `(3, 1)` 表示到下一行跨越三个元素、到下一列跨越一个元素。步幅以元素计数，而非字节。

**`transpose()`** 交换两个轴。此处它改变形状和步幅，同时共享原有数值。下方箭头将两个张量连接到同一存储。

![两种索引映射共享同一存储](../../pytorch-gpu-performance-engineering/reference/diagrams/views-strides.svg)

```python
import torch  # Load the PyTorch library.

x = torch.arange(6).reshape(2, 3)  # Arrange 0 through 5 into two rows of three columns.
y = x.transpose(0, 1)  # Swap rows and columns while sharing the stored values.
print(x.stride())  # Show storage steps for moving to the next row or column.
print(y.stride())  # Show the swapped storage steps after transposing.
```

步幅从 `(3, 1)` 变为 `(1, 3)`。读取 `y` 的一行时，每两个值之间跨越三个存储位置。通过 `y` 改变某值也会改变 `x` 中对应的值。

连续（contiguous）表示数值在所选内存布局中遵循张量的逻辑顺序。在此处按行布局中，转置后的 `y` 不连续。**`contiguous()`** 将其复制为该布局；如果张量本身已是所需布局，则直接返回该张量，不进行复制：

```python
z = y.contiguous()  # Copy the transposed values into row-by-row storage.
print(z.stride())  # Show the storage steps for the new row-by-row layout.
```

该副本按顺序存储 `0, 3, 1, 4, 2, 5`。它与 `y` 的值及形状相同，步幅为 `(2, 1)`，具有独立存储。

**`reshape()`** 按读取顺序重新组合值；**`transpose()`** 交换轴。例如，`x.reshape(3, -1)` 得到形状 `[3, 2]`：`-1` 令 PyTorch 根据六个值计算缺失的大小。重塑在可能时共享存储，否则复制。

| 概念或 API | 简单含义 | 是否复制数据？ |
| --- | --- | --- |
| 视图 | 访问同一组已存储数值的另一种方式 | 否 |
| 步幅 / **`stride()`** | 沿各轴移动的步长 / 返回步长的方法 | 否 |
| **`transpose()`** | 交换两个维度，例如行和列 | 此例中不复制 |
| 连续 | 数值遵循所选布局的预期读取顺序 | 是属性，不是复制操作 |
| **`contiguous()`** | 返回所需连续布局的张量 | 仅在需要时 |
| **`reshape()`** | 按当前读取顺序赋予数值新形状 | 有时复制 |

**`view()`** 方法也能不复制而改变形状，但要求步幅兼容；若请求的形状无法共享存储，则报错。这种情况下 **`reshape()`** 可以创建副本。

**性能联系：** 内核是在 GPU 上执行的函数。它必须找到并读取已存储的值。

- 视图和 **`transpose()`** 的创建成本很低，因为只改变元数据，不搬运张量数值。**`reshape()`** 在共享存储时也同样低成本。
- 步幅决定后续运算使用的地址。相邻地址上的并行读取往往比分散读取更有效，对内存受限工作很重要。连续布局可能有所帮助，具体取决于内核。
- **`contiguous()`** 可能有助于后续运算，但复制会读写整个张量，消耗 GPU 时间、内存带宽及额外空间。一些内核已能高效处理转置输入；请将复制加后续计算与直接在视图上计算作比较。

创建视图不会消除后续计算受限工作中的算术运算。

<a name="mental-model-5"></a>

### 理解要点

形状告诉 PyTorch 如何解释这些数值。步幅告诉它在内存中如何找到数值。视图改变解释方式，却不搬运数值。

<a name="7-dtype-changes-storage-and-numerical-behavior"></a>

## 7. 数据类型改变存储与数值行为

<a name="objective-6"></a>

### 学习目标

比较浮点数的范围、精度和存储，并解释较小的 **`dtype`** 在何时可能改善 GPU 性能。

<a name="how-it-works-6"></a>

### 工作原理

**`dtype`** 指定每个张量元素的存储方式。浮点格式近似表示数值。FP 指浮点数；FP32 或 FP16 中的数字表示每个值的总位数。BF16 指 bfloat16，另一种 16 位格式。

范围是该格式能表示的最大或最小非零数值的幅度。精度是它能保留多少细节。下方每种格式均将位数分为三部分：

- 一位符号位选择正负。
- 指数位确定数值的尺度，控制范围。
- 尾数位存储该尺度内的细节。尾数位越多，相近量级的数值精度越高。

<a name="compare-the-formats"></a>

#### 对比各格式

E4M3 表示四位指数和三位已存储尾数；E5M2 与 E2M1 使用相同命名规则。总位数包含符号位。最大有限值指未应用任何外部缩放前的最大正数，不含无穷大。

| 格式 | 总位数 | 指数位 | 尾数位 | 最大有限值 |
| --- | --- | --- | --- | --- |
| FP64 | 64 | 11 | 52 | ≈ 1.80 × 10³⁰⁸ |
| FP32 | 32 | 8 | 23 | ≈ 3.40 × 10³⁸ |
| FP16 | 16 | 5 | 10 | 65,504 |
| BF16 | 16 | 8 | 7 | ≈ 3.39 × 10³⁸ |
| FP8 E4M3FN | 8 | 4 | 3 | 448 |
| FP8 E5M2 | 8 | 5 | 2 | 57,344 |
| FP4 E2M1 | 4 | 2 | 1 | 6 |

BF16 的范围接近 FP32，但精度低得多。与 FP16 相比，它用三位尾数换取三位指数，存储空间相同。类似地，E5M2 比 E4M3FN 范围更宽，但细节更少。

确切最大值还取决于该格式的编码规则。此处 E4M3 指 **`torch.float8_e4m3fn`** 使用的 E4M3FN 变体；其他 E4M3 变体可能有不同上限。**`torch.float8_e5m2`** 对应 E5M2 行。前四行分别使用 **`torch.float64`**、**`torch.float32`**、**`torch.float16`** 和 **`torch.bfloat16`**。

<a name="stored-bits-and-scaling"></a>

#### 存储位数与缩放

八位组成一字节：FP64 每个值占八字节，FP32 四字节，FP16/BF16 两字节，FP8 一字节。打包的 FP4 每字节存储两个值。这些数量不包括额外的缩放数据和存储开销。

缩放将较小的存储数值映射为较大或较小的工作值：`reconstructed value = stored value × scale`（重建值 = 存储值 × 缩放系数）。例如，FP4 的存储值 `6` 使用缩放系数 `10` 表示 `60`。缩放改变覆盖的范围，但不增加尾数位。缩放系数也必须存储，常由一组值共享。

**`torch.float4_e2m1fn_x2`** 在一字节内存储两个 FP4 值。PyTorch 的 FP8 与 FP4 类型所支持的运算和设备有限；有效算术需要受支持的实现。下方示例使用普通 FP32/BF16 张量，其中逻辑字节数等于元素数乘以每元素字节数。条形图比较同样六个值的存储量，不展示速度。

![相同的形状，不同的字节数](../../pytorch-gpu-performance-engineering/reference/diagrams/dtype-bytes.svg)

```python
import torch  # Load the PyTorch library.

x32 = torch.ones(2, 3, dtype=torch.float32)  # Create two rows of three ones in FP32.
x16 = x32.to(dtype=torch.bfloat16)  # Convert the values to BF16 in new storage.
# Count values, multiply by bytes per value, and print FP32 bytes.
print(x32.numel() * x32.element_size())
print(x16.numel() * x16.element_size())  # Calculate and print the bytes used by the BF16 values.
```

**`element_size`** 返回每元素字节数。以不同 dtype 调用 **`to`** 将数值转换到新存储中，舍入可能丢失细节。例如，FP32 可以区分 `1.0001` 与 `1.0`；BF16 将两者均舍入为 `1.0`。转回 FP32 无法找回丢失的差异。

**性能联系：** 较少的存储位数可以减少内存占用及流量，有助于内存受限工作。计算受限工作只有在 GPU 和内核支持该格式更快的算术时才能获益。转换与缩放增加工作量，也可能需要额外存储。检查数值精度并测量完整路径；位数减半并不保证运行时间减半。

<a name="mental-model-6"></a>

### 理解要点

选择能保留计算所需范围与精度的 **`dtype`**。减少位数可降低 GPU 内存流量并加速受支持的运算；检查结果是否足够准确，并测量完整计算。

<a name="8-device-placement-selects-where-work-happens"></a>

## 8. 设备放置决定工作在哪里发生

<a name="objective-7"></a>

### 学习目标

跟踪 CPU 与 GPU 内存之间的数值移动，并区分 CPU 等待与 GPU 运算之间的依赖。

<a name="how-it-works-7"></a>

### 工作原理

CPU 运行 Python；GPU 运行张量计算。CUDA 是 NVIDIA 的 GPU 计算平台。位于 CUDA **`device`** 上的张量使用 GPU 执行受支持的运算。使用 `"cuda"` 调用 **`to`** 将 CPU 张量复制到 GPU 并返回该张量。

CUDA 工作通常是异步的：Python 可以在 GPU 完成前继续运行。流（stream）是 GPU 运算的有序队列。在同一流中，乘法在后续求和使用其结果前完成。一项 PyTorch 运算可能使用一个或多个内核。

**`item()`** 将单元素张量的值作为 Python 数值返回。对于 CUDA 张量，它等到结果完成并将该单个值复制到 CPU 内存。原张量仍留在 GPU。

![标量返回 CPU；张量仍留在 GPU](../../pytorch-gpu-performance-engineering/reference/diagrams/device-execution.svg)

各列展示值的存储位置。即便张量值位于 GPU，Python 变量名和张量元数据也在 CPU 上管理。

**CUDA 示例：**

```python
import torch  # Load the PyTorch library.

cpu_x = torch.tensor([1., 2., 3.])  # Create three values in CPU memory.
x = cpu_x.to("cuda")  # Copy the values to GPU memory and keep the returned tensor.
y = x * 2  # Double each value on the GPU.
total = y.sum()  # Add all values into a scalar tensor on the GPU.
value = total.item()  # Wait and copy the result into a Python float; total stays on the GPU.
print(value)  # Print the Python number 12.0, already in CPU memory.
```

写成 `print(total.item())` 将最后两个步骤合并：**`item()`** 先执行，再由 Python 打印返回的数值。直接打印 `total` 也会为显示而读取 GPU 数值，可能需要等待；它仍将 `total` 留在 GPU。

将操作数放在兼容的设备上。读取 **`shape`** 或 **`dtype`** 使用 CPU 上的元数据，不将张量值复制回来。

<a name="cpu-waits-and-gpu-dependencies"></a>

#### CPU 等待与 GPU 依赖

同步让工作等待必需的操作完成。等待发生的位置很重要：

- **`torch.cuda.synchronize()`** 阻塞调用它的 CPU 线程，直到当前 CUDA 设备的所有流中此前提交的 GPU 工作完成。**`device`** 参数可选择另一设备。
- **`wait_stream()`**，如 `stream2.wait_stream(stream1)`，允许调用的 CPU 线程继续。将来提交到 `stream2` 的工作会等待调用时已提交到 `stream1` 的工作完成。

这些调用对完成顺序施加约束；两者都不会将值复制到 CPU 内存。当一项运算需要另一项运算的结果时，依赖是必要的。硬件资源允许时，独立的流可以重叠独立工作；但不保证重叠。

**性能联系：** 目标是：

1. 在 GPU 计算期间让 CPU 准备或提交工作。
2. 仅在需要时于 CPU 读取 GPU 结果，避免不必要的等待。
3. 保留正确性所需的依赖；避免对独立工作施加不必要的顺序约束。
4. 提供足够的有效工作使 GPU 保持忙碌。

反复调用 **`item()`** 可能暂停提交工作，并在 GPU 运算之间留下空隙。即使极小的标量读回，也可能因等待而耗时，而非受到内存带宽或算术限制。请测量完整工作负载。

<a name="mental-model-7"></a>

### 理解要点

张量值停留在其设备上，直到被复制。CPU 读取 GPU 结果需要等待；流依赖可以约束 GPU 工作顺序，同时让 CPU 继续执行。

<a name="9-a-model-is-a-sequence-of-tensor-operations"></a>

## 9. 模型是一系列张量运算

<a name="objective-8"></a>

### 学习目标

解释线性层如何通过矩阵乘法计算全部神经元输出，然后跟踪这些值与形状在小型网络中的变化。

<a name="how-it-works-8"></a>

### 工作原理

模型将输入张量转换为输出张量。**`nn.Module`** 将该计算及其状态组织在一起。参数是模型可以学习的张量，例如权重与偏置。前向传播是从输入计算出输出的过程。

样本是一个输入示例；批是多个样本的组合。特征是输入或输出的一个数值分量。此处 `[2, 3, 4]` 表示两个样本，每个样本三个位置，每个位置四个特征。

<a name="one-linear-layer-multiply-then-add-bias"></a>

#### 一个线性层：先乘后加偏置

线性层的输出单元称为神经元。每个神经元计算输入的加权和，再加上一个学习得到的偏置。在 **`nn.Linear`**`(4, 2)` 中：

- **`in_features=4`** 表示每个输入向量有四个特征。
- **`out_features=2`** 表示该层有两个神经元，每个生成一个特征。

每个神经元使用四个输入。权重形状为 `[2, 4]`：每个神经元有一行四个权重。偏置形状为 `[2]`：每个神经元一个偏置。输入最后一轴大小从 4 变为 2，其他大小保持不变。

对于单个输入向量，将输入称为 `x`，权重称为 `W`，偏置称为 `b`，层输出称为 `y`。将 `x` 和 `y` 画成列，整个层即为 `y = Wx + b`：矩阵乘法加偏置。矩阵 `W` 的每行属于一个神经元；每列对应一个输入特征。例如，w₂₃ 是连接输入 3 与神经元 2 的权重。

![线性层同时计算两个神经元的输出](../../pytorch-gpu-performance-engineering/reference/diagrams/linear-matmul.svg)

第一行计算：

y₁ = w₁₁ × x₁ + w₁₂ × x₂ + w₁₃ × x₃ + w₁₄ × x₄ + b₁

第二行使用自己的四个权重与偏置计算 y₂。矩阵乘法将这些加权和汇总到一次层计算中。

对于多个输入，将输入向量放在矩阵 `X` 的各行中。PyTorch 的等效表达式是 `Y = X @ W.T + b`。这里 `@` 表示矩阵乘法，`W.T` 交换权重矩阵的行列。我们的六个输入向量构成 `[6, 4]`；乘以转置后的权重 `[4, 2]` 得到 `[6, 2]`。将相同的两个偏置加到每行中。保留原有批次轴和位置轴得到 `[2, 3, 2]`。

<a name="pass-each-layers-results-to-the-next"></a>

#### 将各层结果传给下一层

ReLU（修正线性单元）将负值替换为零，保留正值。**`nn.ReLU`** 将其应用于每个神经元输出，不改变形状。它是一项没有可学习权重或偏置的独立运算。

神经网络（NN）组合这些计算层。输入层表示所提供的特征，隐藏层生成中间特征，输出层生成最终结果。这里的双神经元层是隐藏层，因为它的数值经 ReLU 后再输入输出层：**`nn.Linear`**`(2, 1)` 产生一个输出特征。网络为 `4 → 2 → 1`。各线性层拥有自己的权重与偏置：第一层使用 `[2, 4]` 和 `[2]`；第二层使用 `[1, 2]` 和 `[1]`。第二层对 ReLU 后接收到的两个特征应用相同的乘加规则。

![一个网络的两种视图：神经元与张量形状](../../pytorch-gpu-performance-engineering/reference/diagrams/module-shapes.svg)

左图跟踪一个四特征向量。右图展示相同网络应用于 `[2, 3, 4]` 中的全部六个向量。批大小与神经元数描述不同的轴；六个向量共享相同的已学习权重。

**`nn.Sequential`** 按列出的顺序将每个模块的输出传给下一模块。

```python
import torch  # Load the PyTorch library.
from torch import nn  # Load the neural-network building blocks.

hidden = nn.Linear(4, 2)  # Give each of two hidden neurons all four input features.
output = nn.Linear(2, 1)  # Combine the two hidden features into one output feature.
model = nn.Sequential(hidden, nn.ReLU(), output)  # Apply hidden layer, ReLU, then output layer.
x = torch.ones(2, 3, 4)  # Create two samples, each with three positions and four features.
y = model(x)  # Apply the same network independently at each of the six positions.
print(y.shape)  # Print [2, 3, 1]: two samples, three positions and one output feature.
```

第一层需要四个输入特征；下一个线性层需要隐藏层产生的两个特征。输出数值取决于初始随机权重和偏置。

最后一轴的宽度取决于任务。此示例每个位置产生一个数值。语言模型通常为每个可能的下一个 token（文本单位，如单词或词片段）生成一个分数。独立的选择步骤从这些分数中选择一个 token；一个 token 并不意味着一个输出神经元。

**性能联系：** 当输入与参数位于 GPU 上时，矩阵计算分成较小的部分并行处理。一个层公式不能保证对应一个 GPU 内核。更多输入向量带来更多算术运算与输出存储；更多输入特征意味着更多权重及算术运算。将向量放在一起处理可以复用权重，提高每读取一个字节对应的算术运算量。
小层可能受内存或启动开销限制；足够大的矩阵计算可以受计算能力限制。ReLU 每个值的算术运算量很小，大张量上通常是内存受限的。上面的示例默认在 CPU 上运行。

<a name="mental-model-8"></a>

### 理解要点

每个线性层将输入与自身权重相乘并加上自身偏置。其输出特征传给下一项运算。线性层改变最后一轴；ReLU 保持形状。任务决定最终输出大小。

<a name="10-training-saves-information-for-a-backward-pass"></a>

## 10. 训练保存用于反向传播的信息

<a name="objective-9"></a>

### 学习目标

解释训练的前向传播、损失、反向传播及参数更新步骤。

<a name="how-it-works-9"></a>

### 工作原理

训练调整参数以降低损失，即衡量预测误差的数值。梯度告诉我们参数的微小变化如何影响损失。Autograd（自动微分）记录计算，并在 **`backward`** 期间用它们计算梯度。

优化器使用这些梯度更新参数。随机梯度下降（SGD）减去梯度与学习率的乘积，学习率是更新的尺度。图中追踪一个权重从预测到更新的过程。

![从前向数值到梯度及更新](../../pytorch-gpu-performance-engineering/reference/diagrams/autograd.svg)

**`requires_grad=True`** 为该权重启用梯度跟踪。**`torch.optim.SGD`** 提供优化器；**`zero_grad()`** 清空旧梯度，**`grad`** 存储已计算的梯度，**`step()`** 更新权重。

```python
import torch  # Load the PyTorch library.

w = torch.tensor(2.0, requires_grad=True)  # Create a learnable weight and track its gradient.
optimizer = torch.optim.SGD([w], lr=0.1)  # Use SGD to update the weight with learning rate 0.1.
optimizer.zero_grad()  # Clear gradients left by any previous training step.
prediction = w * 3  # Multiply the weight by the input to make a prediction.
loss = (prediction - 4) ** 2  # Square the difference between the prediction and target.
loss.backward()  # Calculate the loss gradient and store it in w.grad.
optimizer.step()  # Subtract the gradient times the learning rate from the weight.
```

这里的梯度为 `2 * (6 - 4) * 3 = 12`，所以更新后的权重为 `2 - 0.1 * 12 = 0.8`。每一步之前清空旧梯度，因为 **`backward`** 会累加到已有梯度。

激活值是前向传播的中间值。Autograd 保存其中一些，因为反向计算需要它们。

**性能联系：** 训练增加反向计算，以及保存激活值与梯度所需的内存。反向传播重新读取保存的值并写入梯度；优化器读取梯度并更新参数。每个阶段可能存在不同的瓶颈，保存的张量还会消耗内存容量。

<a name="mental-model-9"></a>

### 理解要点

前向传播进行预测；损失衡量误差；反向传播计算梯度；优化器更新参数。

<a name="11-switching-from-training-to-validation-and-inference"></a>

## 11. 从训练切换到验证与推理

<a name="objective-10"></a>

### 学习目标

跟踪训练、验证与推理流程，并解释哪些步骤需要已知答案、梯度记录及参数更新。

<a name="how-it-works-10"></a>

### 工作原理

训练从样本中学习权重及偏置。验证在独立样本上检查模型，通常在每个 epoch（完整遍历所有训练批次一次）后进行。最终测试在预留的测试数据集上检查选定模型。在监督学习中，这三个数据集均包含输入及已知答案，称为目标值。模型接收输入；损失函数比较预测与目标值。只有训练使用该损失更新参数。

推理使用训练后的模型预测新输入的输出。通常没有正确答案可用，所以预测步骤不需要损失。

评估模式是验证、测试及普通推理的模型层设置。**`model.eval()`** 将模型层设为预测状态；它不会运行测试或选择数据集。

Dropout 是可选层，用于帮助减少过拟合，即模型过于贴合训练样本而无法很好地处理新样本。**`nn.Dropout`** 作用于张量值，在两种模型设置中具有不同行为：

| 模型设置 | Dropout 行为 |
| --- | --- |
| **`model.train()`** | 随机将部分值置零以帮助训练 |
| **`model.eval()`** | 直接传递数值，不作改变，用于预测 |

训练期间，Dropout 还重新缩放保留的值以补偿被丢弃的值。普通推理期间，让 Dropout 保持不启用，使模型使用已学习的特征，而不随机丢弃其中一部分。

梯度记录保存反向传播需要的运算与值。参数的 **`requires_grad=True`** 启用对应权重或偏置的跟踪；标准可学习层默认如此设置。之后 **`loss.backward()`** 计算梯度，供优化器更新参数。

两种设置具有不同职责：**`model.eval()`** 准备模型层行为，不改变梯度记录。**`torch.inference_mode()`** 跳过其代码块内的记录，但不关闭 Dropout。下方验证及推理示例同时使用两者。

<a name="train-then-validate-each-epoch"></a>

#### 训练后在每个 epoch 进行验证

每个训练批次遵循预测 → 损失 → 反向传播 → 梯度 → 参数更新。在所有训练批次完成后，检查独立验证批次，不更新参数。图中箭头展示这个顺序；在下一 epoch 重新开始训练。

![在批次上训练，然后每个 epoch 后验证](../../pytorch-gpu-performance-engineering/reference/diagrams/training-validation.svg)

假定 `model`、`optimizer` 和 `loss_fn` 已准备好。`training_batches` 与 `validation_batches` 各自从独立数据集提供 `(inputs, targets)`；`num_epochs` 设置训练遍历次数。示例打印每个验证批次的损失。

```python
import torch  # Load PyTorch for the gradient-recording context.

for epoch in range(num_epochs):  # Repeat training and validation for each epoch.
    model.train()  # Select training behavior, including active dropout.
    for inputs, targets in training_batches:  # Read a batch and its known answers.
        optimizer.zero_grad()  # Clear gradients from the previous batch.
        predictions = model(inputs)  # Predict and record calculations for backward.
        loss = loss_fn(predictions, targets)  # Compare predictions with known answers.
        loss.backward()  # Calculate gradients for the model's parameters.
        optimizer.step()  # Use gradients to update weights and biases.

    model.eval()  # Prepare the layers for validation: turn off dropout.
    with torch.inference_mode():  # Skip recording; validation needs no backward pass.
        for inputs, targets in validation_batches:  # Read separate validation examples.
            predictions = model(inputs)  # Predict using the current weights.
            loss = loss_fn(predictions, targets)  # Measure error against known answers.
            print(loss.item())  # Report this batch's loss without updating weights.
```

在 **`inference_mode()`** 代码块之外，普通梯度记录恢复。下一 epoch 的 **`model.train()`** 恢复训练的模型层行为。
最终测试在模型选择之后，对测试批次使用相同的评估模式；这些测试样本不得用于训练或模型选择。

<a name="predict-on-new-inputs"></a>

#### 对新输入进行预测

使用已训练的 `model`，输入名为 `new_inputs` 的批次。箭头此时止于预测：此示例没有目标答案、损失、反向传播或优化器更新。Dropout 保持不启用，记录保持关闭。

![使用已训练模型预测新输出](../../pytorch-gpu-performance-engineering/reference/diagrams/inference-controls.svg)

```python
import torch  # Load PyTorch for the gradient-recording context.

model.eval()  # Prepare the layers for prediction: turn off dropout.
with torch.inference_mode():  # Skip recording because no backward pass is needed.
    predictions = model(new_inputs)  # Predict outputs using the learned weights.
print(predictions)  # Use the predictions without changing weights or biases.
```

当这些结果不会进入后续梯度跟踪计算时，使用 **`inference_mode()`**。**`torch.no_grad()`** 也跳过反向传播记录，对结果用于后续梯度跟踪工作的限制较少。两种设置均不改变现有参数的 **`requires_grad`** 标志。

**性能联系：** 在验证和推理中跳过反向传播记录可节省内存与跟踪工作。前向传播仍需读取权重并执行算术，因此仍可能受内存或计算限制。

<a name="mental-model-10"></a>

### 理解要点

训练进行预测、衡量误差并更新权重。验证与测试衡量表现；推理产生预测。**`eval()`** 选择模型层行为，而 **`inference_mode()`** 跳过反向传播所需的记录。

<a name="12-transfers-are-part-of-the-input-pipeline"></a>

## 12. 传输是输入流水线的一部分

<a name="objective-11"></a>

### 学习目标

区分输入准备、复制到 GPU 与模型计算。

<a name="how-it-works-11"></a>

### 工作原理

输入流水线准备数据并将其交给模型。CPU 内存中准备的批次，必须先复制到 GPU 内存才能供 CUDA 模型使用。这种复制称为主机到设备（H2D）传输；这里主机指 CPU。

箭头展示一个批次经过准备、复制和计算。模型需要复制完成后才能使用数据。

![一个批次经过准备、复制与计算](../../pytorch-gpu-performance-engineering/reference/diagrams/input-pipeline.svg)

**CUDA 示例：**

```python
import torch  # Load the PyTorch library.
from torch import nn  # Load the neural-network building blocks.

# Create a linear layer, move its parameters to the GPU, and select evaluation.
model = nn.Linear(4, 2).to("cuda").eval()
cpu_batch = torch.ones(2, 4)  # Prepare two inputs with four features each on the CPU.
gpu_batch = cpu_batch.to("cuda")  # Copy the input batch to the GPU.
with torch.inference_mode():  # Disable gradient recording for the model call.
    output = model(gpu_batch)  # Compute two output features for each input on the GPU.
```

如果后续 GPU 运算仍需要结果，将它们保留在 GPU 上，避免不必要地往返 CPU。

**性能联系：** 模型必须等待下一批输入。准备批次消耗 CPU 时间；H2D 复制使用 CPU–GPU 链路；内核使用 GPU 内存和算术能力。如果交付是较慢的阶段，即使加速模型算术，总延迟也可能几乎不变。将复用数据留在 GPU 避免再次支付同样的传输成本。

<a name="mental-model-11"></a>

### 理解要点

准备批次、将其移动到适当设备，然后计算。

<a name="13-live-tensors-and-reserved-memory-are-different"></a>

## 13. 活跃张量与预留内存不同

<a name="objective-12"></a>

### 学习目标

解释 PyTorch 自动管理的内容，并让矩阵乘法循环不保留不必要的 GPU 内存。

<a name="how-it-works-12"></a>

### 工作原理

PyTorch 通常自动分配和复用 GPU 内存。你控制哪些张量仍然需要，以及一次可以容纳多少工作量。后续运算或反向传播仍可能需要已完成计算的输入或输出。

<a name="why-keep-a-memory-pool"></a>

#### 为什么保留内存池？

分配器为张量提供存储。PyTorch 常用 CUDA 缓存分配器复用合适的空闲块，或向 CUDA 请求更多内存。内存池按需求增长；创建一个张量不会预留整个 GPU。

- 已分配内存（allocated memory）保存活跃张量：程序仍需要的权重、输入、输出及其他值。
- 预留内存（reserved memory）是分配器持有的 GPU 内存。包括活跃分配及保留用于复用的空闲块。
- 缓存容量指这些空闲块。剩余空间可能来自比请求更大的块，或者不再需要其存储的张量。

缓存是可复用的 GPU 存储，并非额外的硬件缓存或保存的计算结果。对于 `y = x @ w`，PyTorch 为 `y` 提供存储，通常来自缓存块。运算还可能需要由 PyTorch 或其库管理的工作空间。

保留内存块可避免反复进行 CUDA 内存分配及潜在 GPU 等待。箭头表明存储从活跃转为可复用或相反，而非数据复制。图中面积仅为示意。

![GPU 内存在活跃使用和缓存复用之间转换](../../pytorch-gpu-performance-engineering/reference/diagrams/allocator.svg)

<a name="when-is-memory-released"></a>

#### 内存何时释放？

变量、列表、视图和 Autograd 保存的值都可能使存储保持活跃。函数返回时局部引用通常消失；当不再有任何内容需要该存储时，它变为可复用。`del` 提前移除一个引用，而不会移除其他引用。循环不创建新的 Python 作用域，所以最后一轮张量变量在循环后仍存在。

普通单流代码无需在每次矩阵乘法后释放内存或同步。PyTorch 和 CUDA 流顺序保证安全复用。可复用存储通常留在预留池中，供下一次分配使用。

<a name="an-everyday-matmul-batch-pattern"></a>

#### 常见矩阵乘法批处理模式

**CUDA 示例：** 在各批次之间保留权重，使用辅助函数限制 GPU 临时张量的生命周期。此处下一消费者需要 CPU 上的预测结果，因此 **`cpu()`** 将其复制到 CPU；若下一运算需要 GPU 上的结果，则将其保留在 GPU。**`torch.inference_mode()`** 跳过反向传播记录。

**`torch.cuda.memory_allocated()`** 报告当前张量字节数；**`torch.cuda.memory_reserved()`** 报告分配器持有的字节数。它们描述当前进程和设备，并非 GPU 全部使用量。

```python
import torch  # Load PyTorch.

w = torch.ones(4, 2, device="cuda")  # Keep one weight matrix for all batches.

def predict_batch(cpu_x):  # Limit temporary tensor references to this function.
    with torch.inference_mode():  # Predict without recording for backpropagation.
        x = cpu_x.to("cuda")  # Allocate GPU storage and copy this input batch.
        y = x @ w  # Let PyTorch provide storage for the [8, 2] result.
        return y.cpu()  # Copy predictions to CPU before local GPU references disappear.

for _ in range(3):  # Process three batches without keeping their GPU outputs.
    cpu_x = torch.ones(8, 4)  # Supply eight input vectors from CPU memory.
    cpu_y = predict_batch(cpu_x)  # Receive CPU predictions; GPU temporaries can be reused.
    print(cpu_y.shape)  # Inspect this batch's [8, 2] output shape.

print(torch.cuda.memory_allocated())  # Live storage still includes w.
print(torch.cuda.memory_reserved())  # Cached blocks may remain for the next batch.
```

权重保持活跃；预留内存可能维持高位供复用。分配器及库状态影响计数器，不能期望仅根据可见张量计算出确切总量。

<a name="practical-memory-habits"></a>

#### 实用内存习惯

- 只保留需要的张量。将 GPU 输出追加到不断增长的列表，会保持其存储活跃。对于日志，存储数值，例如 **`loss.item()`**；当保存的预测应位于 CPU 时，使用 `y.detach().cpu()`。单独使用 **`detach()`** 仍共享同一存储，不释放 GPU 内存。标量读回及 CPU 复制可能等待 GPU；仅在需要时使用。
- 训练时保持梯度记录开启。Autograd 通常在 **`backward()`** 后释放保存的中间值；参数、梯度及优化器状态仍保留。在下一优化步骤的反向计算前，通过 **`optimizer.zero_grad(set_to_none=True)`** 清空旧梯度，除非故意累积梯度。除非需要通过该计算图再次反向传播，否则避免 **`retain_graph=True`**。
- 从能够为输出、运算工作空间及训练状态留出空间的批大小开始。**`torch.cuda.max_memory_allocated()`** 报告自程序启动或重置以来的张量分配峰值。内存不足（OOM）表示无法满足内存分配请求：先检查被保留的张量并减小批次或问题规模。空闲块可能碎片化，因此总大小并不一定代表存在足以容纳新张量的单个块。
- 保持缓存启用。**`torch.cuda.empty_cache()`** 将可释放的空闲块返还 CUDA，这可以帮助其他应用使用 GPU。它不能释放活跃张量，也不能让过大的活跃工作负载装入内存。偶尔需要将内存交给其他应用时再使用，不要在每次矩阵乘法之后调用。默认分配器在分配失败时已经尝试回收缓存块。

**性能联系：** 移除不必要的活跃张量可降低内存容量压力。复用缓存块可避免分配开销。两者都不会改变矩阵乘法必须读写的字节数：内存受限是数据访问速度限制，OOM 是容量不足造成的失败。其他 GPU 分配（如 CUDA 上下文状态）也存在于该池之外。

<a name="mental-model-12"></a>

### 理解要点

PyTorch 管理内存块；你的代码控制张量生命周期。保留下一步需要的内容，释放不必要的引用，并让分配器复用其缓存存储。

<a name="14-batching-groups-samples-vectorization-processes-the-batch"></a>

## 14. 批处理组合样本，向量化处理整个批次

<a name="objective-13"></a>

### 学习目标

区分形成批次与对批次进行计算，并将逐样本循环与等效的整批计算进行比较。

<a name="how-it-works-13"></a>

### 工作原理

样本是一个输入示例。批次是一起处理的一组样本。批处理形成这一组；向量化将重复计算表达为整个张量上的运算，而非对样本进行 Python 循环。

在 `x * 2 + 1` 中，`x` 已是 PyTorch 张量。PyTorch 将每个元素乘以 2，再分别加 1。Python 在此不会自动将数据集分为批次。标量值 `2` 和 `1` 通过广播作用于整个张量，如第 3 课所述。

下方每个样本含两个特征。**`torch.stack()`** 将形状相同的样本张量复制到具有新轴的一个张量。堆叠三个 `[2]` 样本得到 `[3, 2]`：三个样本，每个两个特征。这是显式形成批次的步骤。如果 `x` 通过 **`torch.tensor()`** 直接从三行创建，那么这些行在创建 `x` 时已经组成一组。

比较下方两条路线。箭头展示数据流，而非实测时间。两个示例均在 CPU 上运行，并以相同顺序产生相同的三行结果。

<!-- comparison:start -->

<a name="loop-one-sample-at-a-time"></a>

#### 循环：每次一个样本

分别对每个样本运行计算，仅在所有结果完成后将其堆叠以矩阵形式显示。

![分别计算各样本，再收集结果](../../pytorch-gpu-performance-engineering/reference/diagrams/batching-loop.svg)

```python
import torch  # Load PyTorch.

a = torch.tensor([1., 2.])  # Create sample 1.
b = torch.tensor([3., 4.])  # Create sample 2.
c = torch.tensor([5., 6.])  # Create sample 3.

rows = []  # Collect the separate outputs.
for row in [a, b, c]:  # Visit one sample at a time.
    rows.append(row * 2 + 1)  # Compute this sample.
y = torch.stack(rows)  # Combine finished outputs.
print(y)  # Display the three output rows.
```

<!-- comparison:next -->

<a name="batch-all-three-samples"></a>

#### 批处理：全部三个样本

先堆叠输入。将乘法和加法应用到整个批次，不对样本执行 Python 循环。

![将样本分组后，对批次进行计算](../../pytorch-gpu-performance-engineering/reference/diagrams/batching.svg)

```python
import torch  # Load PyTorch.

a = torch.tensor([1., 2.])  # Create sample 1.
b = torch.tensor([3., 4.])  # Create sample 2.
c = torch.tensor([5., 6.])  # Create sample 3.

x = torch.stack([a, b, c])  # Form a [3, 2] batch.
y = x * 2 + 1  # Compute on all six values.
print(y)  # Display the three output rows.
```

<!-- comparison:end -->

两者都将 `[[3., 5.], [7., 9.], [11., 13.]]` 作为张量打印。在批处理路线中，**`torch.stack()`** 将输入分组；`x * 2 + 1` 对已经形成的批次进行计算。循环路线只将其完成的输出分组。两种计算等效，因为各样本的结果相互独立。
若某个计算需要前一个样本的结果，就不能在不改变算法的情况下替换为这种独立行模式。

在典型训练代码中，**`DataLoader`** 是 PyTorch 用于从数据集加载样本的工具。设置 **`batch_size`**，例如 `DataLoader(dataset, batch_size=32)`，使其按照标准批处理行为自动形成批次。训练循环随后遍历批次，`model(inputs)` 处理当前批次。最后一个批次可以较小。批处理不会将张量移至 GPU；设备放置是单独的步骤。

**性能联系：** 循环三次请求乘法与加法；向量化版本对整个批次各请求一次。在 GPU 上，这可以减少重复的 Python 开销和内核启动。该表达式仍包含两项运算；一行代码不能保证一个内核或加速。分组也有成本，而且仍需处理同样的六个输入值。吞吐量是单位时间内完成的工作量；延迟是完成一个请求所需的时间。更大的批次可以提高吞吐量，但可能消耗更多内存或让请求等待。先检查结果相等，再测量。

<a name="mental-model-13"></a>

### 理解要点

先将样本组成批次，再通过张量运算对批次进行计算。形成批次与计算其结果是不同的步骤。

<a name="15-measure-gpu-time-with-cuda-events"></a>

## 15. 使用 CUDA event 测量 GPU 时间

<a name="objective-14"></a>

### 学习目标

解释 CUDA event、同步和预热如何帮助测量 GPU 工作。

<a name="how-it-works-14"></a>

### 工作原理

CUDA 运算通常是异步的：CPU 将工作提交给 GPU，并可以在 GPU 完成前继续运行 Python。因此，仅在 `y = x @ x` 周围放置 Python 计时器，可能测量到的是提交时间，而非 GPU 工作完成的耗时。

CUDA 流是 GPU 工作的有序队列。CUDA event 是可以放置在该队列中的标记。启用计时后，两个 event 可测量 GPU 到达起始和结束标记之间的时间。

<a name="what-each-function-does"></a>

#### 各函数的作用

| 函数 | 功能 | 此处用途 |
| --- | --- | --- |
| **`torch.cuda.Event()`** | 创建 event；设置 **`enable_timing=True`** 以获取时间戳。仅创建并不会把它放入流。 | 准备起始与结束标记。 |
| **`event.record()`** | 将 event 放入当前 CUDA 流。不等待 GPU 到达该标记。 | 标记工作的开始或结束。 |
| **`torch.cuda.synchronize()`** | 令调用的 CPU 线程等待当前 CUDA 设备上所有流中此前提交的工作。可选 device 参数可以指定另一设备。 | 等待工作及两个标记完成。 |
| **`start.elapsed_time(end)`** | 返回两个已完成 event 之间的时间，单位为毫秒。 | 读取测得的 GPU 时间间隔。 |

event 还可协调流。此处仅使用一个流，侧重计时。

<a name="why-warm-up-first"></a>

#### 为什么先预热？

GPU 预热是在测量前运行同一运算几次。当目标是测量重复使用时，预热旨在减少首次运行的影响：

- CUDA 和相关库可能需要初始化；例如，矩阵运算库可能在第一次调用时加载。
- 可能需要分配内存块和运算工作空间。
- 一些运算或配置需要选择内核、编译或其他准备工作。普通矩阵乘法并不意味着每次调用都编译新内核。
- GPU 的时钟频率可能在设备变忙时变化。

创建输入张量时已完成部分准备。使用待测的相同形状、dtype 和运算预热。下方五次运行用于展示这种模式，并不保证时钟频率或耗时稳定。测量首次请求是不同目标，因此当启动成本是关注点时，应保留这些成本。

<a name="a-simple-matrix-multiplication-timer"></a>

#### 简单的矩阵乘法计时器

**CUDA 示例：** 创建输入、预热，再对一次矩阵乘法计时。下面记录的所有工作使用相同的当前流和设备。

```python
import torch  # Load PyTorch.

x = torch.randn(4096, 4096, device="cuda")  # Create the GPU input matrix.
start = torch.cuda.Event(enable_timing=True)  # Prepare a timed start marker.
end = torch.cuda.Event(enable_timing=True)  # Prepare a timed end marker.

for _ in range(5):  # Run five illustrative warm-up calculations.
    y = x @ x  # Warm up the same matrix multiplication.
torch.cuda.synchronize()  # Finish warm-up before starting the measurement.

start.record()  # Submit the start marker without waiting for it.
y = x @ x  # Submit the matrix multiplication.
end.record()  # Submit the end marker after the multiplication.
torch.cuda.synchronize()  # Wait until the device's submitted work finishes.

elapsed_ms = start.elapsed_time(end)  # Read the completed GPU interval in milliseconds.
print(f"GPU time: {elapsed_ms:.2f} ms")  # Display this measurement.
```

第一次同步完成预热。第二次同步保证可以安全读取经过的时间。计时器测量 GPU 标记间的时间，而非 CPU 在 **`torch.cuda.synchronize()`** 内停留多久。

示意图仅追踪计时部分。每条泳道从上到下阅读：指向 GPU 的箭头表示提交；返回箭头意味着 CPU 的等待可以结束。带阴影的 GPU 区域覆盖两个时间戳之间的区间。泳道展示示例顺序，而非耗时或准确的重叠模式。

![CPU 提交工作；GPU event 标记其耗时](../../pytorch-gpu-performance-engineering/reference/diagrams/timing.svg)

**`start.record()`** 与 **`end.record()`** 放置标记；它们不会让 CPU 等待 GPU 完成。**`torch.cuda.synchronize()`** 是显式的 CPU 等待。为了缩小等待范围，**`end.synchronize()`** 等待 GPU 到达该 event，而不是等待整个设备上无关的工作。

<a name="what-does-the-number-include"></a>

#### 数值包含什么？

创建输入、预热和打印不在测量区间内。区间可能包含 CPU 提交工作期间 GPU 的空闲间隙；不一定等于内核执行时间之和。其他 GPU 活动也可能影响结果。

单次测量仅为示范。为了进行更稳定的比较，在相同形状、dtype 与计算下重复测量，并检查正确性。还可在标记之间放置多个相同调用，再将经过时间除以调用次数得到平均值。

**性能联系：** GPU 时间测量应用的一个部分。总请求延迟还包括准备、传输及其他工作。当目标是完整耗时，应使用包含完成等待的实际时间计时器。计时器告诉你耗时多久，而性能分析帮助解释原因。

<a name="mental-model-14"></a>

### 理解要点

预热、标记 GPU 区间、等待完成，然后读取毫秒数。CPU 提交、GPU 执行、CPU 等待是流程的不同部分。

<a name="16-torchcompile-can-combine-gpu-operations"></a>

## 16. torch.compile 可以合并 GPU 运算

<a name="objective-15"></a>

### 学习目标

解释 **`torch.compile()`** 如何合并 GPU 运算，并将其结果与普通 PyTorch 执行进行比较。

<a name="how-it-works-15"></a>

### 工作原理

**`torch.compile()`** 创建 PyTorch 函数或模型的优化版本。它分析张量运算并为受支持的部分生成代码，旨在使重复执行更快。一项有用的 GPU 优化是内核融合。

<a name="two-operations-potentially-one-kernel"></a>

#### 两项运算，可能只有一个内核

GPU 内核是在 GPU 上运行的函数。内核融合将多个运算合并为一个内核。考虑 CUDA 张量 `x` 上的这些逐元素计算：

```python
a = x * 2  # Multiply every input value by two.
b = a + 3  # Add three to each multiplied value.
```

普通 PyTorch 执行称为即时执行（eager execution）：当 Python 执行到这些运算时便运行它们。对于这两个简单的 CUDA 运算，通常会启动两个内核：

1. 乘法：读取 `x`，乘以 2，并写入中间张量 `a`。
2. 加法：读取 `a`，加 3，并写入输出张量 `b`。

中间张量存储在 GPU 全局内存中：即用于张量存储的主要 GPU 内存。使用融合时，一个内核可以读取 `x`、完成两项计算并写入 `b`。这避免在全局内存中保存并重新读取完整张量 `a`；临时值保留在计算内部。

下方方框展示内存与计算；箭头展示数值流向。下方路径是一种可能的融合实现，而非实测结果。

![两个独立内核或一个融合内核](../../pytorch-gpu-performance-engineering/reference/diagrams/compilation.svg)

融合可以节省一次内核启动以及 `a` 的额外内存流量。乘法与加法仍会发生。仅将 `b = x * 2 + 3` 写在一行 Python 代码中，并不会在普通即时执行中融合它们。

<a name="a-complete-example"></a>

#### 完整示例

**CUDA 示例：** 运行需要兼容的 NVIDIA GPU、启用 CUDA 的 PyTorch，以及能够正常工作的编译器后端（生成可执行代码的组件）。阅读示例无需设置环境。

当对应输出值在数值容差范围内一致时，**`torch.allclose()`** 返回 `True`；容差是浮点结果允许的微小差异。

```python
import torch  # Load PyTorch.

def my_function(x):  # Define the two calculations to optimize together.
    a = x * 2  # Multiply each input value by two.
    b = a + 3  # Add three to each multiplied value.
    return b  # Return the final tensor.

x = torch.randn(1024, 1024, device="cuda")  # Create a matrix on the GPU.
result1 = my_function(x)  # Calculate the ordinary eager result.
optimized_function = torch.compile(my_function)  # Create a callable optimized version.
result2 = optimized_function(x)  # Run it; the first call may compile code.
print(torch.allclose(result1, result2))  # Check agreement for this input; expect True.
```

两种版本都计算 `x * 2 + 3` 并返回与 `x` 相同的形状。例如，输入值 `4` 变为 `11`。代码检查该输入上的结果一致性；它没有展示是否发生融合，也没有展示两种版本的运行速度。

<a name="compilation-takes-time-too"></a>

#### 编译也需要时间

创建优化函数一次并重复使用。由于编译耗时，首次调用可能较慢。后续兼容调用可以复用已编译代码；输入形状或其他条件变化可能再次触发编译。

**性能联系：** 更少的启动与中间内存流量可能有助于这些简单运算，但不保证融合或加速。使用第 15 课的预热及 GPU 计时方法比较相同输入下的重复调用，将正确性检查留在计时区域外。如果启动时间很重要，则单独测量首次调用延迟。要确认内核数量，使用性能分析器，即记录实际运行运算的工具。

<a name="mental-model-15"></a>

### 理解要点

**`torch.compile()`** 可以重新组织相同计算的运行方式。融合可以节省启动及中间内存流量；检查结果，并在将编译时间纳入考量后测量收益。

