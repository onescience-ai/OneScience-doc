# UpSample2D

UpSample2D(in_dim, out_dim, input_resolution, output_resolution)

通过可学习的线性变换和像素重排实现二维空间上采样。

**参数:**

- **in_dim** (*int*) – 输入通道数
- **out_dim** (*int*) – 输出通道数
- **input_resolution** (*tuple[int, int]*) – 输入空间维度 (H, W)
- **output_resolution** (*tuple[int, int]*) – 输出空间维度 (H', W')

**形状:**

- 输入: (B, N, C<sub>in</sub>)，其中 N = H × W
- 输出: (B, M, C<sub>out</sub>)，其中 M = H' × W'

```
>>> upsample = UpSample2D(128, 64, (64, 128), (128, 256))
>>> x = torch.randn(8, 8192, 128)
>>> out = upsample(x)
>>> out.shape
torch.Size([8, 32768, 64])
```

