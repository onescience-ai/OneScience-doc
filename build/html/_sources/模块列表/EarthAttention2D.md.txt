# EarthAttention2D

EarthAttention2D(dim, input_resolution, window_size, num_heads, qkv_bias=True, qk_scale=None, attn_drop=0.0, proj_drop=0.0)

具有地球位置偏置的二维窗口注意力机制。

**参数:**

- **dim** (*int*) – 输入通道数
- **input_resolution** (*tuple[int, int]*) – 输入空间分辨率 (lat, lon)
- **window_size** (*tuple[int, int]*) – 窗口大小 (Wlat, Wlon)
- **num_heads** (*int*) – 注意力头数量
- **qkv_bias** (*bool, optional*) – 是否在 QKV 上添加偏置，默认为 True
- **qk_scale** (*float, optional*) – 覆盖默认的 QK 缩放系数，默认为 None
- **attn_drop** (*float, optional*) – 注意力权重的 dropout 比例，默认为 0.0
- **proj_drop** (*float, optional*) – 输出的 dropout 比例，默认为 0.0

**形状:**

- 输入 x: (B × num_lon, num_lat, N, C)，其中 N = Wlat × Wlon
- 输入 mask (可选): (num_lon, num_lat, N, N)，值为 0 或 -∞
- 输出: (B × num_lon, num_lat, N, C)

```
>>> # 地表变量的注意力计算
>>> attn = EarthAttention2D(
...     dim=128,
...     input_resolution=(128, 256),
...     window_size=(8, 8),
...     num_heads=4
... )
>>> # num_lat=lat // window_size_2 = 128//8=16
>>> # num_lon=lon // window_size_3 = 256//8=32
>>> # 输入: (B*num_lon, num_lat, Wlat*Wlon, C)
>>> #      = (4*32, 16, 8*8, 128)
>>> #      = (128, 16, 64, 128)
>>> x = torch.randn(128, 16, 64, 128)
>>> out = attn(x)
>>> out.shape
torch.Size([128, 16, 64, 128])
```

