# PatchRecovery3D

PatchRecovery3D(img_size, patch_size, in_chans, out_chans)

将 patch 嵌入恢复为三维图像。

**参数:**

- **img_size** (*tuple[int, int, int]*) – 目标图像尺寸 (P, H, W)
- **patch_size** (*tuple[int, int, int]*) – 每个 patch 的大小 (patch_p, patch_h, patch_w)
- **in_chans** (*int*) – 输入特征通道数
- **out_chans** (*int*) – 输出图像通道数

**形状:**

- 输入: (B, in_chans, P', H', W')
- 输出: (B, out_chans, P, H, W)

```
>>> patch_recovery = PatchRecovery3D(
...     img_size=(13, 128, 256),
...     patch_size=(1, 4, 4),
...     in_chans=192,
...     out_chans=5
... )
>>> x = torch.randn(4, 192, 13, 32, 64)
>>> out = patch_recovery(x)
>>> out.shape
torch.Size([4, 5, 13, 128, 256])
```

