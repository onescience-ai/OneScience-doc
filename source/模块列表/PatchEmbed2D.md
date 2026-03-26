# PatchEmbed2D

PatchEmbed2D(img_size, patch_size, in_chans, embed_dim, norm_layer=None)

将二维图像分割为不重叠的 patch 并嵌入到向量空间。

**参数:**

- **img_size** (*tuple[int, int]*) – 输入图像尺寸 (H, W)
- **patch_size** (*tuple[int, int]*) – 每个 patch 的大小 (patch_h, patch_w)
- **in_chans** (*int*) – 输入图像通道数
- **embed_dim** (*int*) – 每个 patch 嵌入后的向量维度
- **norm_layer** (*nn.Module, optional*) – 归一化层，默认为 None。常用: nn.LayerNorm

**形状:**

- 输入: (B, C, H, W)
- 输出: (B, embed_dim, H', W')，其中 H' = ⌈H / patch_h⌉，W' = ⌈W / patch_w⌉

```
>>> patch_embed = PatchEmbed2D(
...     img_size=(128, 256),
...     patch_size=(4, 4),
...     in_chans=3,
...     embed_dim=96
... )
>>> x = torch.randn(8, 3, 128, 256)
>>> out = patch_embed(x)
>>> out.shape
torch.Size([8, 96, 32, 64])
```

