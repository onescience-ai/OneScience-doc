# Transformer3DBlock

Transformer3DBlock(dim, input_resolution, num_heads, window_size=None, shift_size=None, mlp_ratio=4.0, qkv_bias=True, qk_scale=None, drop=0.0, attn_drop=0.0, drop_path=0.0, act_layer=nn.GELU, norm_layer=nn.LayerNorm)

带有移位窗口机制的三维 Transformer 块。

**注意**

该模块会自动对输入进行零填充以确保空间维度能被窗口大小整除，计算完成后自动裁剪回原始分辨率。移位窗口通过 `torch.roll` 实现，并使用注意力掩码避免非相邻窗口间的信息泄漏。

**参数:**

- **dim** (*int*) – 输入特征通道数
- **input_resolution** (*tuple[int, int, int]*) – 输入空间分辨率 (pressure_levels, lat, lon)
- **num_heads** (*int*) – 注意力头数量
- **window_size** (*tuple[int, int, int], optional*) – 窗口大小 (Wpl, Wlat, Wlon)，默认为 (2, 6, 12)
- **shift_size** (*tuple[int, int, int], optional*) – 窗口移位大小 (shift_pl, shift_lat, shift_lon)，默认为 (1, 3, 6)
- **mlp_ratio** (*float, optional*) – MLP 隐藏层维度与嵌入维度的比例，默认为 4.0
- **qkv_bias** (*bool, optional*) – 是否在 QKV 上添加偏置，默认为 True
- **qk_scale** (*float, optional*) – 覆盖默认的 QK 缩放系数，默认为 None
- **drop** (*float, optional*) – Dropout 比例，默认为 0.0
- **attn_drop** (*float, optional*) – 注意力权重的 dropout 比例，默认为 0.0
- **drop_path** (*float, optional*) – 随机深度比例，默认为 0.0
- **act_layer** (*nn.Module, optional*) – 激活函数层，默认为 nn.GELU
- **norm_layer** (*nn.Module, optional*) – 归一化层，默认为 nn.LayerNorm

**形状:**

- 输入: (B, L, C)，其中 L = Pl × Lat × Lon
- 输出: (B, L, C)

```
>>> # 基础用法
>>> # input_resolution=(13, 128, 256), L=13*128*256=425984
>>> block = Transformer3DBlock(
...     dim=192,
...     input_resolution=(13, 128, 256),
...     num_heads=6,
...     window_size=(2, 6, 12),
...     shift_size=(1, 3, 6)
... )
>>> # 输入序列格式: (B, L, C)
>>> x = torch.randn(4, 425984, 192)
>>> out = block(x)
>>> out.shape
torch.Size([4, 425984, 192])
```

