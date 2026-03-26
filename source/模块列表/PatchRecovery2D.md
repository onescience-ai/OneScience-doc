# PatchRecovery2D

PatchRecovery2D(img_size, patch_size, in_chans, out_chans)

将 patch 嵌入恢复为二维图像。

**参数:**

- **img_size** (*tuple[int, int]*) – 目标图像尺寸 (H, W)
- **patch_size** (*tuple[int, int]*) – 每个 patch 的大小 (patch_h, patch_w)
- **in_chans** (*int*) – 输入特征通道数
- **out_chans** (*int*) – 输出图像通道数

**形状:**

- 输入: (B, in_chans, H', W')
- 输出: (B, out_chans, H, W)

```
>>> patch_recovery = PatchRecovery2D(
...     img_size=(128, 256),
...     patch_size=(4, 4),
...     in_chans=96,
...     out_chans=3
... )
>>> x = torch.randn(8, 96, 32, 64)
>>> out = patch_recovery(x)
>>> out.shape
torch.Size([8, 3, 128, 256])
```

