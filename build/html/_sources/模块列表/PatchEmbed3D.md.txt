# PatchEmbed3D

PatchEmbed3D(img_size, patch_size, in_chans, embed_dim, norm_layer=None)

将三维图像分割为不重叠的 patch 并嵌入到向量空间。

**参数:**

- **img_size** (*tuple[int, int, int]*) – 输入图像尺寸 (P, H, W)
- **patch_size** (*tuple[int, int, int]*) – 每个 patch 的大小 (patch_p, patch_h, patch_w)
- **in_chans** (*int*) – 输入图像通道数
- **embed_dim** (*int*) – 每个 patch 嵌入后的向量维度
- **norm_layer** (*nn.Module, optional*) – 归一化层，默认为 None

**形状:**

- 输入: (B, C, P, H, W)
- 输出: (B, embed_dim, P', H', W')，其中 P' = ⌈P / patch_p⌉，H' = ⌈H / patch_h⌉，W' = ⌈W / patch_w⌉

```
>>> patch_embed = PatchEmbed3D(
...     img_size=(13, 128, 256),
...     patch_size=(1, 4, 4),
...     in_chans=5,
...     embed_dim=192
... )
>>> x = torch.randn(4, 5, 13, 128, 256)
>>> out = patch_embed(x)
>>> out.shape
torch.Size([4, 192, 13, 32, 64])
```

