# DownSample2D

DownSample2D(in_dim, input_resolution, output_resolution)

通过空间合并和线性变换实现二维空间下采样。

**参数:**

- **in_dim** (*int*) – 输入通道数
- **input_resolution** (*tuple[int, int]*) – 输入空间维度 (H, W)
- **output_resolution** (*tuple[int, int]*) – 输出空间维度 (H', W')

**形状:**

- 输入: (B, N, C<sub>in</sub>)，其中 N = H × W
- 输出: (B, M, C<sub>out</sub>)，其中 M = H' × W'，C<sub>out</sub> = 2 × C<sub>in</sub>

```
>>> downsample = DownSample2D(64, (128, 256), (64, 128))
>>> x = torch.randn(8, 32768, 64)
>>> out = downsample(x)
>>> out.shape
torch.Size([8, 8192, 128])
```

