# DownSample3D

DownSample3D(in_dim, input_resolution, output_resolution)

通过空间合并和线性变换实现三维空间下采样。

**注意**

该模块通过 2×2 空间合并将 4 个相邻像素组合，使通道数从 C 扩展到 4C，然后通过线性层映射到 2C。填充操作确保输入空间维度能够均匀下采样。

**参数:**

- **in_dim** (*int*) – 输入通道数
- **input_resolution** (*tuple[int, int, int]*) – 输入空间维度 (P, H, W)
- **output_resolution** (*tuple[int, int, int]*) – 输出空间维度 (P', H', W')，其中 P' ≤ P

**形状:**

- 输入: (B, N, C<sub>in</sub>)，其中 N = P × H × W
- 输出: (B, M, C<sub>out</sub>)，其中 M = P' × H' × W'，C<sub>out</sub> = 2 × C<sub>in</sub>

```
>>> downsample = DownSample3D(128, (13, 128, 256), (13, 64, 128))
>>> x = torch.randn(4, 425984, 128)
>>> out = downsample(x)
>>> out.shape
torch.Size([4, 106496, 256])
```

