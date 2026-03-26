# FuserLayer

FuserLayer(dim, input_resolution, depth, num_heads, window_size, mlp_ratio=4.0, qkv_bias=True, qk_scale=None, drop=0.0, attn_drop=0.0, drop_path=0.0, norm_layer=nn.LayerNorm)

由多个 **Transformer3DBlock** 组成的基础三维 Transformer 层。

**参数:**

- **dim** (*int*) – 输入特征通道数
- **input_resolution** (*tuple[int, int, int]*) – 输入空间分辨率 (pressure_levels, lat, lon)
- **depth** (*int*) – Transformer 块的数量
- **num_heads** (*int*) – 注意力头数量
- **window_size** (*tuple[int, int, int]*) – 窗口大小 (Wpl, Wlat, Wlon)
- **mlp_ratio** (*float, optional*) – MLP 隐藏层维度与嵌入维度的比例，默认为 4.0
- **qkv_bias** (*bool, optional*) – 是否在 QKV 上添加偏置，默认为 True
- **qk_scale** (*float, optional*) – 覆盖默认的 QK 缩放系数，默认为 None
- **drop** (*float, optional*) – Dropout 比例，默认为 0.0
- **attn_drop** (*float, optional*) – 注意力权重的 dropout 比例，默认为 0.0
- **drop_path** (*float or tuple[float], optional*) – 随机深度比例，可为单个值或每层不同值的元组，默认为 0.0
- **norm_layer** (*nn.Module, optional*) – 归一化层，默认为 nn.LayerNorm

**形状:**

- 输入: (B, L, C)，其中 L = Pl × Lat × Lon
- 输出: (B, L, C)

```
>>> # 6 层 Transformer
>>> # input_resolution=(13, 128, 256), L=13*128*256=425984
>>> layer = FuserLayer(
...     dim=192,
...     input_resolution=(13, 128, 256),
...     depth=6,
...     num_heads=6,
...     window_size=(2, 6, 12)
... )
>>> x = torch.randn(4, 425984, 192)
>>> out = layer(x)
>>> out.shape
torch.Size([4, 425984, 192])
```

